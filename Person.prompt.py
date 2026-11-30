class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getAge(self):
        return self.age


p1 = Person('omkar',20)
print(p1.name)
print(p1.getAge())
