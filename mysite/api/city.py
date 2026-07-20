from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import City
from mysite.db.schema import CitySchema


city_router = APIRouter(prefix='/city', tags=['City'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@city_router.post('/create', response_model=CitySchema)
async def create(data: CitySchema, db: Session = Depends(get_db)):
    city_db = City(**data.dict())

    db.add(city_db)
    db.commit()
    db.refresh(city_db)

    return city_db


@city_router.get('/list', response_model=list[CitySchema])
async def list(db: Session = Depends(get_db)):
    city_db = db.query(City).all()

    return city_db


@city_router.get('/detail/{city_id}', response_model=CitySchema)
async def detail(city_id: int, db: Session = Depends(get_db)):
    city_db = db.query(City).filter(City.id == city_id).first()

    if not city_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='mynday city jok!')

    return city_db


@city_router.put('/update/{city_id}', response_model=CitySchema)
async def update(city_id: int, data: CitySchema, db: Session = Depends(get_db)):
    city_db = db.query(City).filter(City.id == city_id).first()

    if not city_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='mynday city jok!!!')

    for key, value in data.dict().items():
        setattr(city_db, key, value)

    db.commit()
    db.refresh(city_db)

    return city_db


@city_router.delete('/delete/{city_id}', response_model=dict)
async def delete(city_id: int, db: Session = Depends(get_db)):
    city_db = db.query(City).filter(City.id == city_id).first()

    if not city_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='mynday city jok eken!')

    db.delete(city_db)
    db.commit()

    return {'status': 'Ийгиликтуу очурулду'}


