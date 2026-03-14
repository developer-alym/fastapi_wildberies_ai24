from pydantic import BaseModel
from typing import Optional
from .models import StatusUser

class UserProfileSchema(BaseModel):
    username: str
    first_name: str
    last_name: str
    age: int | None
    phone_number: str
    profile_image: str
    status: StatusUser

class RegisterSchema(BaseModel):
    username: str
    first_name: str
    last_name: str
    phone_number: str
    password: str  # fjadsfjjfksadjfdsjkl

class LoginSchema(BaseModel):
    username: str
    password: str


class CategorySchema(BaseModel):
    category_name: str

class SubCategorySchema(BaseModel):
    category_id: int  # 4
    sub_category_name: str   # women

class ProductSchema(BaseModel):
    category_id: int
    sub_category_id: int
    product_name: str
    description: Optional[str]
    price: int
    product_image: str

class ImageProductSchema(BaseModel):
    product_id: int
    image: str

class ReviewSchema(BaseModel):
    user_id: int
    product_id: int
    comment: str
    stars: int
    images: str
    video: str

class CartSchema(BaseModel):
    user_id: int

class CartItemSchema(BaseModel):
    cart_id: int
    product_id: int
    quantity: int

class FavoriteSchema(BaseModel):
    user_id: int
    product_id: int
    like: bool


    





