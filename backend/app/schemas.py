from pydantic import BaseModel, EmailStr, Field

class RegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    password: str = Field(min_length=6)
    role: str = "cliente"

class LoginIn(BaseModel):
    email: EmailStr
    password: str

class ProductIn(BaseModel):
    name: str
    description: str = ""
    price: float = Field(gt=0)
    category: str = "Geral"

class OrderItemIn(BaseModel):
    product_id: int
    quantity: int = Field(ge=1, le=30)

class OrderIn(BaseModel):
    restaurant_id: int
    items: list[OrderItemIn]

class StatusIn(BaseModel):
    status: str
