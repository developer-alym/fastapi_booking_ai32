from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import BookingHotel
from mysite.db.schema import BookingHotelSchema


booking_hotel_router = APIRouter(prefix='/booking_hotel', tags=['BookingHotel'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@booking_hotel_router.post('/create', response_model=BookingHotelSchema)
async def create(data: BookingHotelSchema, db: Session = Depends(get_db)):
    booking_hotel_db = BookingHotel(**data.dict())

    db.add(booking_hotel_db)
    db.commit()
    db.refresh(booking_hotel_db)
    return booking_hotel_db


@booking_hotel_router.get('/list', response_model=list[BookingHotelSchema])
async def list(db: Session = Depends(get_db)):
    booking_hotel_db = db.query(BookingHotel).all()

    return booking_hotel_db


@booking_hotel_router.get('/detail/{booking_hotel_id}', response_model=BookingHotelSchema)
async def detail(booking_hotel_id: int, data: BookingHotelSchema, db: Session = Depends(get_db)):
    booking_hotel_db = db.query(BookingHotel).filter(BookingHotel.id == booking_hotel_id)

    if not booking_hotel_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='mynday bron jok!')

    return booking_hotel_db


@booking_hotel_router.put('/update/{booking_hotel_id', response_model=BookingHotelSchema)
async def update(booking_hotel_id: int, data: BookingHotelSchema, db: Session = Depends(get_db)):
    booking_hotel_db = db.query(BookingHotel).filter(BookingHotel.id == booking_hotel_id).first()

    if not booking_hotel_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='mynday bron jok')

    for key, value in data.dict().items():
        setattr(booking_hotel_db, key, value)

    db.commit()
    db.refresh(booking_hotel_db)

    return booking_hotel_db


@booking_hotel_router.delete('/delete/{booking_hotel_id}', response_model=dict)
async def delete(booking_hotel_id: int, db: Session = Depends(get_db)):
    booking_hotel_db = db.query(BookingHotel).filter(BookingHotel.id == booking_hotel_id).first()

    if not booking_hotel_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='mynday bron jok eken!')

    db.delete(booking_hotel_id)
    db.commit()

    return {'status': 'Успешно, бронь отменено!'}







