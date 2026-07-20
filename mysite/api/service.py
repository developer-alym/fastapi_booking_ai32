from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import Service
from mysite.db.schema import ServiceSchema


service_router = APIRouter(prefix='/service', tags=['Service'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@service_router.post('/create', response_model=ServiceSchema)
async def create(data: ServiceSchema, db: Session = Depends(get_db)):
    service_db = Service(**data.dict())

    db.add(service_db)
    db.commit()
    db.refresh(service_db)

    return service_db


@service_router.get('/list', response_model=list[ServiceSchema])
async def list(db: Session = Depends(get_db)):
    service_db = db.query(Service).all()

    return service_db


@service_router.get('/detail/{service_id}', response_model=ServiceSchema)
async def detail(service_id: int, db: Session = Depends(get_db)):
    service_db = db.query(Service).filter(Service.id == service_id).first()

    if not service_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='mynday service jok!')

    return service_db


@service_router.put('/update/{service_id}', response_model=ServiceSchema)
async def update(service_id: int, data: ServiceSchema, db: Session = Depends(get_db)):
    service_db = db.query(Service).filter(Service.id == service_id).first()

    if not service_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='mynday service jok!!!')

    for key, value in data.dict().items():
        setattr(service_db, key, value)

    db.commit()
    db.refresh(service_db)

    return service_db


@service_router.delete('/delete/{service_id}', response_model=dict)
async def delete(service_id: int, db: Session = Depends(get_db)):
    service_db = db.query(Service).filter(Service.id == service_id).first()

    if not service_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='mynday service jok eken!')

    db.delete(service_db)
    db.commit()

    return {'status': 'Ийгиликтуу очурулду'}


