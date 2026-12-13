# Hypothetical rates, not current official pricing.
input_rate = 0.40  # USD per million tokens
output_rate = 1.60
requests = 10000
for input_tokens, output_tokens in [(1000, 20), (1000, 100), (1000, 500)]:
    cost = (input_tokens * input_rate + output_tokens * output_rate) / 1_000_000
    print(f'Input: {input_tokens}, Output: {output_tokens}')
    print(f'Cost per request: ${cost:.6f}; Total: ${cost * requests:.2f}')
