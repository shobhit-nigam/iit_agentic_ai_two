def greet():
    print("hello")

greet() 

print(type(greet))
print("-----------------------")

async def new_greet():
    print("hello")

result = new_greet() 

print(result)

print(type(result))
result.close()

