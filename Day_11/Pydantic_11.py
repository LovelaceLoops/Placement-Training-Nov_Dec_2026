# import typing

# def greet(user : str) -> str:
#     return user

# print(f"User's name = {greet(123)}")

from pydantic import BaseModel,EmailStr,ValidationError
from typing import Optional

class User(BaseModel):
    id : int
    name : str
    # email : EmailStr
    is_active : bool = True
    # nickname : Optional[str] = None

try:
    User(id = "abc", name = "Mrunal")
except ValidationError as e:
    print(e)

# user_data = {
#     "age" : "25",
#     "email" : "mrunal@abc.com",
#     "is_active" : "true"
# }

# user = User(**user_data)
# print(user.age)
# print(user.model_dump())




