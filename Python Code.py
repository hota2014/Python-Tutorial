class Greeting:

    def __init__(self, name):
        self.name = name
        self.age = 30  # Example attribute

    def say_hello(self):
        return f"Hello, {self.name}! You age is {self.age}."


greeting = Greeting("Alice")
print(greeting.say_hello())

hello = Greeting("Bob")
print(hello.say_hello())

