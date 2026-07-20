from .view import UserProfileView, CountryView, HotelView
from fastapi import FastAPI
from sqladmin import Admin

def setup(app: FastAPI):
    admin = Admin(app)
    admin.add_view(UserProfileView)
    admin.add_view(CountryView)
    admin.add_view(HotelView)



