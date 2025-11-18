print("Hello, py")

#Create a class named Person and use __init__() function to assign values for name and age
class Person:
    def __init__(self, name, age): # where self is current instance or object of a class
        self.name = name 
        self.age = age
p1 = Person("Omkar", 19)
print(f"{p1.name} + {p1.age}")

     