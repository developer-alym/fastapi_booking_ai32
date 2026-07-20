from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import ImageRoom
from mysite.db.schema import ImageRoomSchema


image_room_router = APIRouter(prefix='/image_room', tags=['ImageRoom'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@image_room_router.post('/create', response_model=ImageRoomSchema)
async def create(data: ImageRoomSchema, db: Session = Depends(get_db)):
    image_room_db = ImageRoom(**data.dict())

    db.add(image_room_db)
    db.commit()
    db.refresh(image_room_db)

    return image_room_db


@image_room_router.get('/list', response_model=list[ImageRoomSchema])
async def list(db: Session = Depends(get_db)):
    image_room_db = db.query(ImageRoom).all()

    return image_room_db


@image_room_router.get('/detail/{image_room_id}', response_model=ImageRoomSchema)
async def detail(image_room_id: int, db: Session = Depends(get_db)):
    image_room_db = db.query(ImageRoom).filter(ImageRoom.id == image_room_id).first()

    if not image_room_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='mynday image room jok!')

    return image_room_db


@image_room_router.put('/update/{image_room_id}', response_model=ImageRoomSchema)
async def update(image_room_id: int, data: ImageRoomSchema, db: Session = Depends(get_db)):
    image_room_db = db.query(ImageRoom).filter(ImageRoom.id == image_room_id).first()

    if not image_room_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='mynday image room jok!!!')

    for key, value in data.dict().items():
        setattr(image_room_db, key, value)

    db.commit()
    db.refresh(image_room_db)

    return image_room_db


@image_room_router.delete('/delete/{image_room_id}', response_model=dict)
async def delete(image_room_id: int, db: Session = Depends(get_db)):
    image_room_db = db.query(ImageRoom).filter(ImageRoom.id == image_room_id).first()

    if not image_room_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='mynday image room jok eken!')

    db.delete(image_room_id)
    db.commit()

    return {'status': 'Ийгиликтуу очурулду'}


