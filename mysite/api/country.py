from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import Country
from mysite.db.schema import CountrySchema


country_router = APIRouter(prefix='/country', tags=['Country'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@country_router.post('/create', response_model=CountrySchema)
async def create(data: CountrySchema, db: Session = Depends(get_db)):
    country_db = Country(**data.dict())

    db.add(country_db)
    db.commit()
    db.refresh(country_db)

    return country_db


@country_router.get('/list', response_model=list[CountrySchema])
async def list(db: Session = Depends(get_db)):
    country_db = db.query(Country).all()

    return country_db


@country_router.get('/detail/{country_id}', response_model=CountrySchema)
async def detail(country_id: int, db: Session = Depends(get_db)):
    country_db = db.query(Country).filter(Country.id == country_id).first()

    if not country_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='mynday country jok!')

    return country_db


@country_router.put('/update/{country_id}', response_model=CountrySchema)
async def update(country_id: int, data: CountrySchema, db: Session = Depends(get_db)):
    country_db = db.query(Country).filter(Country.id == country_id).first()

    if not country_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='mynday country jok!!!')

    for key, value in data.dict().items():
        setattr(country_db, key, value)

    db.commit()
    db.refresh(country_db)

    return country_db


@country_router.delete('/delete/{country_id}', response_model=dict)
async def delete(country_id: int, db: Session = Depends(get_db)):
    country_db = db.query(Country).filter(Country.id == country_id).first()

    if not country_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='mynday country jok eken!')

    db.delete(country_db)
    db.commit()

    return {'status': 'Ийгиликтуу очурулду'}


