# Trainer solutions
Foundation: change prompt to travel helpdesk and repeat with different requested lengths. Compare measured TTFT and total latency; do not assume a fixed speedup.
Application: define semaphore=asyncio.Semaphore(2) inside main; wrap each resolve_ticket call in async with semaphore in a new coroutine; gather these coroutines. Compare total times, not individual latency alone.
Advanced: replace Ticket fields with Literal['damaged','wrong_item','other'], eligible: bool, summary: str = Field(min_length=1); retain strict and extra forbid. Update instructions and expected mock object. Use pytest.raises(ValidationError) for invalid category and extra field, and ValueError for missing parsed output. Live cases must be scored against explicit return policy, not mock results.
