import tiktoken
enc = tiktoken.get_encoding("o200k_base")
budget = 40
short = "Please reset your router."
long = "Please reset your router and check the power light. " * 10
# TODO: count both inputs, check the budget, then shorten the long input.
