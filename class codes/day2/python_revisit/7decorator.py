def logging_decorator(original_function):

    def wrapper():
        print("Function execution started")

        original_function()

        print("Function execution completed")

    return wrapper

@logging_decorator 
def greet():
    print("Hello, Avengers!")

greet()