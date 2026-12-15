class Calculator:
    def add(self,a,b):
        print("addition=",a+b)
    def sub(self,a,d):
        print("subtraction ",a-b)
    def div(self,a,b):
        print("divison",a/b)
    def mul(self,a,b):
        print("multiplication",a*b)
c = Calculator()
a = int(input("enter the frist number: "))
b = int(input("enter the second number: "))
c.add(a,b)
c.mul(a,b)
c.sub(a,b)
if b != 0:
    c.div(a,b)
else:
    print("division is not possible")