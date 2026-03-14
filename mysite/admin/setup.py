from .view import UserProfileView, CategoryView, SubCategoryView, ProductView
from fastapi import FastAPI
from db.database import engine
from sqladmin import Admin


def setup_admin(app: FastAPI):
    admin = Admin(app, engine=engine)
    admin.add_view(UserProfileView)
    admin.add_view(CategoryView)
    admin.add_view(SubCategoryView)
    admin.add_view(ProductView)

