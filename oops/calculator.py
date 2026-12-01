class calculator:
    def __init__(self,a,b):
        self.a=a
        self.b=b

    def add(self):
        return self.a + self.b

    def sub(self):
        return self.a - self.b

    def mul(self):
        return self.a * self.b

    def div(self):
        return self.a / self.b

a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
calc = calculator(a,b)
print("Addition of two numbers is:",calc.add())
print("Subtraction of two numbers is:",calc.sub())
print("Multiplication of two numbers is:",calc.mul())
print("Division of two numbers is:",calc.div())