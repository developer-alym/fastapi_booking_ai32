from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import Hotel
from mysite.db.schema import HotelSchema


hotel_router = APIRouter(prefix='/hotel', tags=['Hotel'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@hotel_router.post('/create', response_model=HotelSchema)
async def create(data: HotelSchema, db: Session = Depends(get_db)):
    hotel_db = Hotel(**data.dict())

    db.add(hotel_db)
    db.commit()
    db.refresh(hotel_db)

    return hotel_db


@hotel_router.get('/list', response_model=list[HotelSchema])
async def list(db: Session = Depends(get_db)):
    hotel_db = db.query(Hotel).all()

    return hotel_db


@hotel_router.get('/detail/{hotel_id}', response_model=HotelSchema)
async def detail(hotel_id: int, db: Session = Depends(get_db)):
    hotel_db = db.query(Hotel).filter(Hotel.id == hotel_id).first()

    if not hotel_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='mynday hotel jok!')

    return hotel_db


@hotel_router.put('/update/{hotel_id}', response_model=HotelSchema)
async def update(hotel_id: int, data: HotelSchema, db: Session = Depends(get_db)):
    hotel_db = db.query(Hotel).filter(Hotel.id == hotel_id).first()

    if not hotel_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='mynday hotel jok!!!')

    for key, value in data.dict().items():
        setattr(hotel_db, key, value)

    db.commit()
    db.refresh(hotel_db)

    return hotel_db


@hotel_router.delete('/delete/{hotel_id}', response_model=dict)
async def delete(hotel_id: int, db: Session = Depends(get_db)):
    hotel_db = db.query(Hotel).filter(Hotel.id == hotel_id).first()

    if not hotel_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='mynday hotel jok eken!')

    db.delete(hotel_db)
    db.commit()

    return {'status': 'Ийгиликтуу очурулду'}


