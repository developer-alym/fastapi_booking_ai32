from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import ImageHotel
from mysite.db.schema import ImageHotelSchema


image_hotel_router = APIRouter(prefix='/image_hotel', tags=['ImageHotel'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@image_hotel_router.post('/create', response_model=ImageHotelSchema)
async def create(data: ImageHotelSchema, db: Session = Depends(get_db)):
    image_hotel_db = ImageHotel(**data.dict())

    db.add(image_hotel_db)
    db.commit()
    db.refresh(image_hotel_db)

    return image_hotel_db


@image_hotel_router.get('/list', response_model=list[ImageHotelSchema])
async def list(db: Session = Depends(get_db)):
    image_hotel_db = db.query(ImageHotel).all()

    return image_hotel_db


@image_hotel_router.get('/detail/{image_hotel_id}', response_model=ImageHotelSchema)
async def detail(image_hotel_id: int, db: Session = Depends(get_db)):
    image_hotel_db = db.query(ImageHotel).filter(ImageHotel.id == image_hotel_id).first()

    if not image_hotel_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='mynday image hotel jok!!!')
    return image_hotel_db


@image_hotel_router.put('/update/{image_hotel_id}', response_model=ImageHotelSchema)
async def update(image_hotel_id: int, data: ImageHotelSchema, db: Session = Depends(get_db)):
    image_hotel_db = db.query(ImageHotel).filter(ImageHotel.id == image_hotel_id).first()

    if not image_hotel_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='mynday image hotel jok!!!')

    for key, value in data.dict().items():
        setattr(image_hotel_db, key, value)

    db.commit()
    db.refresh(image_hotel_db)

    return image_hotel_db


@image_hotel_router.delete('/delete/{image_hotel_id}', response_model=dict)
async def delete(image_hotel_id: int, db: Session = Depends(get_db)):
    image_hotel_db = db.query(ImageHotel).filter(ImageHotel.id == image_hotel_id).first()

    if not image_hotel_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='mynday image hotel jok eken!')

    db.delete(image_hotel_id)
    db.commit()

    return {'status': 'Ийгиликтуу очурулду'}


