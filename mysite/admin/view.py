from mysite.db.models import UserProfile, Country, Hotel
from sqladmin import ModelView


class UserProfileView(ModelView, model=UserProfile):
    column_list = [UserProfile.id, UserProfile.username]

class CountryView(ModelView, model=Country):
    column_list = [Country.id, Country.country_name]

class HotelView(ModelView, model=Hotel):
    column_list = [Hotel.country, Hotel.hotel_name]

