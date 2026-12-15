class student:
    def __init__(self,name,m1,m2,m3):
        self.name = name
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3
    def greet(self):
        print(f"hello, {self.name}")
    def percent(self):
        print(f"name: {self.name} \npercentage: {(self.m1 + self.m2 +self.m3)/300*100}")
s1 = student("sharmila",77,69,56)
s2 = student("jaya",55,97,66)
s2.percent()