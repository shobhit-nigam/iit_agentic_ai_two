import tiktoken

encoder = tiktoken.get_encoding('o200k_base')
primary = ['Artificial intelligence is transforming industries.', \
             'Hello world', 
             'Unbelievable', 
             '1234567890', 
             'Artificial Intelligence', 
             'artificial intelligence', 
             'Hello!!!']
secondary = ['hello',
'Hello',
'HELLO',
' hello',
'Machine Learning',
'MachineLearning',
'AI AI AI AI AI',
'😊😊😊',
'नमस्ते',
'print("Hello World")']
for text in secondary: 
    tokens = encoder.encode(text)
    print('\nOriginal text:', text)
    print('Token IDs:', tokens)
    print('Number of words:', len(text.split()))
    print('Number of tokens:', len(tokens))
    for token in tokens:
        print(token, '->', repr(encoder.decode([token])))
