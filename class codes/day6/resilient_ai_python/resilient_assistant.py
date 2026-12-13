"""Sequential teaching demo. Python 3.10+. Offline by default."""
import argparse
import asyncio
import os
import random
import time


class TemporaryFailure(Exception):
    pass


class PermanentFailure(Exception):
    pass


class CircuitBreaker:
    def __init__(self, threshold=3, cooldown=5):
        self.threshold = threshold
        self.cooldown = cooldown
        self.failures = 0
        self.opened = None

    def allow(self):
        if self.opened is None:
            return True
        if time.monotonic() - self.opened >= self.cooldown:
            print('[CIRCUIT] HALF-OPEN: testing recovery')
            return True
        print('[CIRCUIT] OPEN: skipping primary')
        return False

    def success(self):
        if self.opened is not None:
            print('[CIRCUIT] CLOSED: recovered')
        self.failures = 0
        self.opened = None

    def failure(self):
        self.failures += 1
        if self.failures >= self.threshold:
            self.opened = time.monotonic()
            print('[CIRCUIT] OPEN: failure threshold reached')


class Provider:
    def __init__(self, name, live=False, faults=(), backend="openai", model=None):
        self.name = name
        self.live = live
        self.faults = list(faults)
        self.backend = backend
        self.model = model

    async def generate(self, prompt, timeout):
        # Inject failures BEFORE contacting a real provider.
        fault = self.faults.pop(0) if self.faults else 'ok'
        if fault == '503':
            raise TemporaryFailure('Injected HTTP 503')
        if fault == '401':
            raise PermanentFailure('Injected HTTP 401')
        if fault == 'slow':
            await asyncio.sleep(timeout + 1)
        if not self.live:
            await asyncio.sleep(0.05)
            return f'[SIMULATED {self.name}] Machine learning learns patterns from data.'
        if self.backend == 'ollama':
            import ollama
            try:
                client = ollama.AsyncClient(host=os.getenv('OLLAMA_HOST', 'http://127.0.0.1:11434'), timeout=timeout)
                response = await client.chat(model=self.model, messages=[{'role': 'user', 'content': prompt}])
                return response.message.content
            except ollama.ResponseError as exc:
                if exc.status_code in (408, 429) or (exc.status_code or 0) >= 500:
                    raise TemporaryFailure(f'Ollama HTTP {exc.status_code}') from None
                raise PermanentFailure(f'Ollama HTTP {exc.status_code}') from None
            except (ConnectionError, OSError) as exc:
                raise TemporaryFailure(type(exc).__name__) from None
            except Exception as exc:
                import httpx
                if isinstance(exc, httpx.RequestError):
                    raise TemporaryFailure(type(exc).__name__) from None
                raise
        import openai as sdk
        try:
            # Disable SDK retries so our own retry policy is visible.
            async with sdk.AsyncOpenAI(max_retries=0, timeout=timeout) as client:
                response = await client.responses.create(model=self.model, input=prompt, max_output_tokens=300)
                return response.output_text
        except sdk.APIConnectionError as exc:
            raise TemporaryFailure(type(exc).__name__) from None
        except sdk.APIStatusError as exc:
            status = exc.status_code
            body = str(getattr(exc, 'body', '')).lower()
            if status == 429 and any(x in body for x in ('insufficient_quota', 'credit balance', 'billing')):
                raise PermanentFailure('Quota/billing error') from None
            if status in (408, 429) or status >= 500:
                raise TemporaryFailure(f'HTTP {status}') from None
            raise PermanentFailure(f'HTTP {status}') from None


async def call(provider, prompt, timeout):
    # A wall-clock limit for this attempt, not a guarantee of server cancellation.
    return await asyncio.wait_for(provider.generate(prompt, timeout), timeout=timeout)


async def answer(primary, backup, breaker, prompt, timeout):
    # Three total attempts = initial call plus two retries.
    for attempt in range(3):
        if not breaker.allow():
            break
        print(f'[CALL] {primary.name}: attempt {attempt + 1}')
        try:
            result = await call(primary, prompt, timeout)
            breaker.success()
            return primary.name, result
        except PermanentFailure as exc:
            print(f'[STOP] {exc}; no retry')
            # Fail closed on authentication/configuration errors.
            return 'None', 'Configuration error. Contact the administrator.'
        except (TemporaryFailure, asyncio.TimeoutError) as exc:
            print(f'[FAIL] {str(exc) or "Timeout"}')
            breaker.failure()
            if breaker.opened is not None:
                break
            if attempt < 2:
                delay = 2 ** attempt + random.uniform(0, 0.2)
                print(f'[BACKOFF] {delay:.2f}s')
                await asyncio.sleep(delay)
    print(f'[FALLBACK] {backup.name}')
    try:
        return backup.name, await call(backup, prompt, timeout)
    except (TemporaryFailure, PermanentFailure, asyncio.TimeoutError):
        return 'Human support', 'AI service unavailable. Please contact support.'


async def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scenario', choices=['healthy','retry','timeout','outage','auth','both-down'], default='retry')
    parser.add_argument('--mode', choices=['simulation','openai','ollama'], default='simulation')
    parser.add_argument('--timeout', type=float, default=None, help='Per-attempt deadline in seconds')
    args = parser.parse_args()
    live = args.mode != 'simulation'
    if args.timeout is not None and args.timeout <= 0:
        parser.error('Timeout must be positive')
    if live:
        from dotenv import load_dotenv
        load_dotenv()
        if not os.getenv('OPENAI_API_KEY'):
            parser.error('Missing OPENAI_API_KEY in .env')
    faults = {'healthy':[], 'retry':['503','503'], 'timeout':['slow'], 'outage':['503']*3, 'auth':['401'], 'both-down':['503']*3}
    primary_model = os.getenv('OPENAI_MODEL', 'gpt-4o')
    backup_model = os.getenv('OPENAI_FALLBACK_MODEL', 'gpt-4o-mini')
    primary = Provider(f'OpenAI/{primary_model}', live, faults[args.scenario], model=primary_model)
    if args.mode == 'ollama':
        backup_model = os.getenv('OLLAMA_MODEL', 'llama3.2:3b')
        backup = Provider(f'Ollama/{backup_model}', True, ['503'] if args.scenario == 'both-down' else [], backend='ollama', model=backup_model)
    else:
        backup = Provider(f'OpenAI/{backup_model}' if live else 'Simulated backup', live, ['503'] if args.scenario == 'both-down' else [], model=backup_model)
    breaker = CircuitBreaker()
    timeout = args.timeout if args.timeout is not None else (60 if live else 1)
    prompt = 'Explain machine learning in one simple sentence.'
    print('Mode:', args.mode + (' (real calls with optional injected faults)' if live else ' (offline)'))
    async def request():
        name, result = await answer(primary, backup, breaker, prompt, timeout)
        print(f'[RESULT] {name}: {result}\n')
    await request()
    if args.scenario == 'outage':
        print('--- Second request: circuit still open ---')
        await request()
        print('--- Waiting for cooldown ---')
        await asyncio.sleep(breaker.cooldown)
        print('--- Third request: recovery probe ---')
        await request()


if __name__ == '__main__':
    asyncio.run(main())
