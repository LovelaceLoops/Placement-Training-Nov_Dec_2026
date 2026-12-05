from pydantic import BaseModel

class Address(BaseModel):
    city : str
    pincode : int

class Customer(BaseModel):
    name : str
    address : Address

data = {
    "name" : "Mrunal",
    "address" : {"city" : "Mumbai","pincode" : "4006065"}
}

customer = Customer(**data)
print(customer.address.city)
