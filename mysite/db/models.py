from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, Enum, ForeignKey, Text, Date, Boolean
from .database import Base
from typing import Optional
from enum import Enum as PyEnum
from datetime import datetime, date


class UserRole(str, PyEnum):
    owner = 'owner'
    client = 'client'


class RoomType(str, PyEnum):
    single = 'single'
    double = 'double'
    family = 'family'
    suite = 'suite'


class RoomStatus(str, PyEnum):
    free = 'free'
    booking = 'booking'


class ReviewStars(int, PyEnum):
    one = 1
    two = 2
    three = 3
    four = 4
    five = 5
    six = 6
    seven = 7
    eight = 8
    nine = 9
    ten = 10


class UserProfile(Base):
    __tablename__ = 'user_profile'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    last_name: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    username: Mapped[str] = mapped_column(String(32), unique=True)
    email: Mapped[str] = mapped_column(String(32), unique=True)
    age: Mapped[int] = mapped_column(Integer, default=0)
    phone_number: Mapped[str | None] = mapped_column(String(13), unique=True, nullable=True)
    profile_image: Mapped[str | None] = mapped_column(String(32), nullable=True)
    role: Mapped[UserRole] = mapped_column(Enum(UserRole), default=UserRole.client)
    password: Mapped[String] = mapped_column(String)

    user_hotels: Mapped[list['Hotel']] = relationship('Hotel',
                                            back_populates='user', cascade='all, delete-orphan')
    review_users: Mapped[list['Review']] = relationship('Review',
                                            back_populates='user', cascade='all, delete-orphan')
    user_booking: Mapped[list['BookingHotel']] = relationship('BookingHotel',
                                            back_populates='user', cascade='all, delete-orphan')
    refresh_token: Mapped[list['RefreshToken']] = relationship('RefreshToken',
                                            back_populates='user', cascade='all, delete-orphan')

    def __str__(self):
        return self.username


class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    token: Mapped[str] = mapped_column(String, nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))

    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='refresh_token')




class Country(Base):
    __tablename__ = 'country'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    country_name: Mapped[str] = mapped_column(String(32), unique=True)

    country_hotels: Mapped[list['Hotel']] = relationship('Hotel',
                                            back_populates='country', cascade='all, delete-orphan')

    def __repr__(self):
        return self.country_name


class City(Base):
    __tablename__ = 'city'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_name: Mapped[str] = mapped_column(String(32))

    city_hotels: Mapped[list['Hotel']] = relationship('Hotel',
                                            back_populates='city', cascade='all, delete-orphan')


class Service(Base):
    __tablename__ = 'service'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    service_name: Mapped[str] = mapped_column(String(32), unique=True)
    service_icon: Mapped[str] = mapped_column(String(32))

    service_hotels: Mapped[list['Hotel']] = relationship('Hotel',
                                            back_populates='service', cascade='all, delete-orphan')


class Hotel(Base):
    __tablename__ = 'hotel'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_name: Mapped[str] = mapped_column(String(32))
    hotel_image: Mapped[str] = mapped_column(String(32))
    description: Mapped[str] = mapped_column(Text)
    country_id: Mapped[int] = mapped_column(ForeignKey('country.id'))
    city_id: Mapped[int] = mapped_column(ForeignKey('city.id'))
    owner_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    service_id: Mapped[int] = mapped_column(ForeignKey('service.id'))

    country: Mapped['Country'] = relationship('Country', back_populates='country_hotels')
    city: Mapped['City'] = relationship('City', back_populates='city_hotels')
    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='user_hotels')
    service: Mapped['Service'] = relationship('Service', back_populates='service_hotels')

    hotel_images: Mapped[list['ImageHotel']] = relationship('ImageHotel',
                                                back_populates='hotel', cascade='all, delete-orphan')

    hotel_rooms: Mapped[list['Room']] = relationship('Room',
                                                back_populates='hotel', cascade='all, delete-orphan')
    review_hotels: Mapped[list['Review']] = relationship('Review',
                                                back_populates='hotel', cascade='all, delete-orphan')
    hotel_booking: Mapped[list['BookingHotel']] = relationship('BookingHotel',
                                                back_populates='hotel', cascade='all, delete-orphan')


    def __repr__(self):
        return f'{self.country}, {self.hotel_name}'

class ImageHotel(Base):
    __tablename__ = 'image_hotel'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    image: Mapped[str] = mapped_column(String(32))
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))

    hotel: Mapped['Hotel'] = relationship('Hotel', back_populates='hotel_images')


class Room(Base):
    __tablename__ = 'room'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    room_number: Mapped[int] = mapped_column(Integer, default=0)
    room_image: Mapped[str] = mapped_column(String(32))
    room_type: Mapped['RoomType'] = mapped_column(Enum(RoomType), default=RoomType.suite)
    room_status: Mapped['RoomStatus'] = mapped_column(Enum(RoomStatus), default=RoomStatus.booking)
    price: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[date] = mapped_column(Date, default=date.today())
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))

    hotel: Mapped['Hotel'] = relationship('Hotel', back_populates='hotel_rooms')

    room_images: Mapped[list['ImageRoom']] = relationship('ImageRoom',
                                                back_populates='room', cascade='all, delete-orphan')
    room_booking: Mapped[list['BookingHotel']] = relationship('BookingHotel',
                                                              back_populates='room', cascade='all, delete-orphan')


class ImageRoom(Base):
    __tablename__ = 'image_room'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    image: Mapped[str] = mapped_column(String(32))
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))

    room: Mapped['Room'] = relationship('Room', back_populates='room_images')


class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    comment: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    stars: Mapped[ReviewStars | None] = mapped_column(Enum(ReviewStars), nullable=True)
    created_at: Mapped[date] = mapped_column(Date, default=date.today())
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))

    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='review_users')
    hotel: Mapped['Hotel'] = relationship('Hotel', back_populates='review_hotels')



class BookingHotel(Base):
    __tablename__ = 'booking_hotel'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    check_in: Mapped[date] = mapped_column(Date)
    check_out: Mapped[date] = mapped_column(Date)
    grow_up: Mapped[int] = mapped_column(Integer, default=0)
    children: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[date] = mapped_column(Date, default=date.today())
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))

    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='user_booking')
    hotel: Mapped['Hotel'] = relationship('Hotel', back_populates='hotel_booking')
    room: Mapped['Room'] = relationship('Room', back_populates='room_booking')
