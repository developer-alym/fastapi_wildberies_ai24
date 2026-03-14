from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from db.database import SessionLocal
from db.models import UserProfile
from db.schema import UserProfileSchema
from typing import List


user_router = APIRouter(prefix='/user', tags=['UserProfile'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# @user_router.post('/create', response_model=UserProfileSchema)
# async def create_user(user_data: UserProfileSchema, db: Session = Depends(get_db)):
#     user_db = UserProfile(**user_data.dict())
#     db.add(user_db)
#     db.commit()
#     db.refresh(user_db)
#     return user_db

@user_router.get('/list', response_model=List[UserProfileSchema])
async def list_user(db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).all()
    return user_db


@user_router.get('/detail', response_model=UserProfileSchema)
async def detail_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday adam jok')
    return user_db
