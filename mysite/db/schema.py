from pydantic import BaseModel
from typing import Optional
from .models import UserRole, RoomType, RoomStatus, ReviewStars
from datetime import date

class UserProfileSchema(BaseModel):
    first_name: str | None
    last_name: str | None
    username: str
    email: str
    age: int
    phone_number: str | None
    profile_image: str | None
    role: UserRole
    password: str


class RegisterSchema(BaseModel):
    first_name: str | None
    last_name: Optional[str]
    username: str
    phone_number: str
    email: str
    password: str


class LoginSchema(BaseModel):
    username: str
    password: str


class CountrySchema(BaseModel):
    country_name: str


class CitySchema(BaseModel):
    city_name: str


class ServiceSchema(BaseModel):
    service_name: str
    service_icon: str


class HotelSchema(BaseModel):
    hotel_name: str
    hotel_image: str
    description: str
    country_id: int
    city_id: int
    owner_id: int
    service_id: int


class ImageHotelSchema(BaseModel):
    image: str
    hotel_id: int


class RoomSchema(BaseModel):
    room_number: int
    room_image: str
    room_type: RoomType
    room_status: RoomStatus
    price: int
    hotel_id: int


class ImageRoomSchema(BaseModel):
    image: str
    room_id: int


class ReviewSchema(BaseModel):
    comment: Optional[str]
    stars: ReviewStars | None
    user_id: int
    hotel_id: int


class BookingHotelSchema(BaseModel):
    check_in: date
    check_out: date
    grow_up: int
    children: int
    user_id: int
    hotel_id: int
    room_id: int
