from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from db.database import SessionLocal
from db.models import UserProfile, RefreshToken, Cart
from db.schema import RegisterSchema, LoginSchema
from passlib.context import CryptContext
from datetime import timedelta, datetime, timezone
from jose import jwt
from config import SECRET_KEY, ACCESS_EXPIRE_TOKEN, REFRESH_EXPIRE_TOKEN, ALGORITHM


auth_router = APIRouter(prefix='/auth', tags=['Authorization'])
context_hash = CryptContext(schemes='bcrypt', deprecated='auto')

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_password_hash(password):
    return context_hash.hash(password)

def verify_password(plain_password, hashed_password):
    return context_hash.verify(plain_password, hashed_password)


def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_EXPIRE_TOKEN)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def create_refresh_token(data: dict):
    return create_access_token(data=data, expires_delta=timedelta(days=REFRESH_EXPIRE_TOKEN))


@auth_router.post('/register', response_model=dict)
async def register(register_data: RegisterSchema, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.username == register_data.username).first()
    if user_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Mynday adam regitration bolgon')

    hashed_password = get_password_hash(register_data.password)
    user = UserProfile(
        username=register_data.username,
        first_name=register_data.first_name,
        last_name=register_data.last_name,
        phone_number=register_data.phone_number,
        password=hashed_password
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    cart_db = Cart(user_id=user.id)
    db.add(cart_db)
    db.commit()
    db.refresh(cart_db)

    return {'message': 'Ийгиликтуу регистрация болдунуз'}



@auth_router.post('/login', response_model=dict)
async def login(login_data: LoginSchema, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.username == login_data.username).first()

    if not user_db or not verify_password(login_data.password, user_db.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='username je password tuure emes')

    access_token = create_access_token({'sub': user_db.username})
    refresh_token = create_refresh_token({'sub': user_db.username})

    refresh_db = RefreshToken(user_id=user_db.id, token=refresh_token)
    db.add(refresh_db)
    db.commit()
    db.refresh(refresh_db)

    return {
        'access_token': access_token,
        'refresh_token': refresh_token,
        'type': 'bearer',
        'owner': user_db.username
    }


@auth_router.post('/logout', response_model=dict)
async def logout(refresh_token: str, db: Session = Depends(get_db)):
    refresh_db = db.query(RefreshToken).filter(RefreshToken.token == refresh_token).first()
    if not refresh_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Mynday adam token jok')
    db.delete(refresh_db)
    db.commit()
    return {'message': 'success logout'}


@auth_router.post('/create_access', response_model=dict)
async def create_access(refresh_token: str, db: Session = Depends(get_db)):
    refresh_db = db.query(RefreshToken).filter(RefreshToken.token == refresh_token).first()
    if not refresh_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Mynday refresh token jok')
    access_token = create_access_token({'sub': refresh_db.user_id})
    return {
        'access_token': access_token,
        'owner': refresh_db.user_id
    }



