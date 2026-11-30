'''
def deco_example(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

@deco_example
def greet():
    print("Hello World")

greet()
'''

def changecase(func):
    def inner():
        return func().upper()
    return inner

@changecase
def myfunction():
    return "Hello world"

print(myfunction())