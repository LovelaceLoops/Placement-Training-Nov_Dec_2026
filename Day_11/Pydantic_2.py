from pydantic import BaseModel,EmailStr,Field

class Product(BaseModel):
    title : str = Field(min_length =3,max_length=50)
    price : float = Field(gt=0,lt=100,description="Must be greater than zero")
    contact_email : EmailStr

item = Product(title = "Laptop", price=50,contact_email = "sales@abc.com")