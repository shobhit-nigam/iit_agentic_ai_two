#[expression for item in collection]

powers = [45, 90, 70, 100, 85] 

qualified = [p+5 for p in powers if p>=80 ]

print(qualified)