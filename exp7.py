class Student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    def  display(self):
        print("name",self.name)
        print("Roll Number :",self.roll)

s1=Student("sara",101)
s1.display()
