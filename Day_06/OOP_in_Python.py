class Person:
    dept = "AIML"
    def __init__(self,name,age,):
        self.name = name
        self.age = age

    def getAge(self):
        return self.age

p1 = Person("Mrunal", 20)
p_name = p1.name
print(f"Name = {p_name}")

p_age = p1.getAge()
print(f"Age = {p_age}")

p_dept = p1.dept
print(f"Department = {p_dept}")
