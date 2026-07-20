from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import Room
from mysite.db.schema import RoomSchema


room_router = APIRouter(prefix='/room', tags=['Room'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@room_router.post('/create', response_model=RoomSchema)
async def create(data: RoomSchema, db: Session = Depends(get_db)):
    room_db = Room(**data.dict())

    db.add(room_db)
    db.commit()
    db.refresh(room_db)

    return room_db


@room_router.get('/list', response_model=list[RoomSchema])
async def list(db: Session = Depends(get_db)):
    room_db = db.query(Room).all()

    return room_db


@room_router.get('/detail/{room_id}', response_model=RoomSchema)
async def detail(room_id: int, db: Session = Depends(get_db)):
    room_db = db.query(Room).filter(Room.id == room_id).first()

    if not room_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='mynday room jok!')

    return room_db


@room_router.put('/update/{room_id}', response_model=RoomSchema)
async def update(room_id: int, data: RoomSchema, db: Session = Depends(get_db)):
    room_db = db.query(Room).filter(Room.id == room_id).first()

    if not room_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='mynday room jok!!!')

    for key, value in data.dict().items():
        setattr(room_db, key, value)

    db.commit()
    db.refresh(room_db)

    return room_db


@room_router.delete('/delete/{room_id}', response_model=dict)
async def delete(room_id: int, db: Session = Depends(get_db)):
    room_db = db.query(Room).filter(Room.id == room_id).first()

    if not room_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='mynday room jok eken!')

    db.delete(room_db)
    db.commit()

    return {'status': 'Ийгиликтуу очурулду'}


