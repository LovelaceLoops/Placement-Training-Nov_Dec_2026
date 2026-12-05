from pydantic import BaseModel,EmailStr,Field

class Student_Registration(BaseModel):
    name : str = Field(min_length=3,max_length=30)
    email : EmailStr 
    age : int = Field(gt=18,description="Age must be older than 18")

registration = Student_Registration(name = input("Enter your name"),
                                    email = input("Enter valid email id"),
                                    age =int(input("Enter your age")))

print(registration)
