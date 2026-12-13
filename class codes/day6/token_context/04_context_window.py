# Local simulation, not an API call.
capacity = 1000
for input_tokens, output_budget in [(400, 300), (800, 300), (950, 50)]:
    total = input_tokens + output_budget
    print(f'Input: {input_tokens}, Output budget: {output_budget}, Total: {total}')
    print('Remaining capacity:', capacity - total if total <= capacity else 0)
    print('Fits' if total <= capacity else 'Exceeds capacity', '\n')
