from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from db.models import SubCategory
from db.schema import SubCategorySchema
from db.database import SessionLocal


sub_category_router = APIRouter(prefix='/sub_category', tags=['SubCategory'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@sub_category_router.post('/create', response_model=SubCategorySchema)
async def create_sub_category(sub_data: SubCategorySchema, db: Session = Depends(get_db)):
    sub_db = SubCategory(sub_category_name=sub_data.sub_category_name, category_id=sub_data.category_id)
    db.add(sub_db)
    db.commit()
    db.refresh(sub_db)
    return sub_db


@sub_category_router.get('/list', response_model=list[SubCategorySchema])
async def list_sub_category(db: Session = Depends(get_db)):
    sub_db = db.query(SubCategory).all()
    return sub_db

@sub_category_router.get('/detail/{sub_id}', response_model=SubCategorySchema)
async def detail_sub_category(sub_category_id: int, db: Session = Depends(get_db)):
    sub_db = db.query(SubCategory).filter(SubCategory.id == sub_category_id).first()
    if not sub_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday sub-category jok')
    return sub_db


@sub_category_router.put('/update/{sub_id}', response_model=SubCategorySchema)
async def update_sub_category(sub_category_id: int, sub_data: SubCategorySchema, db: Session = Depends(get_db)):
    sub_db = db.query(SubCategory).filter(SubCategory.id == sub_category_id).first()
    if not sub_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday sub-category jok')
    sub_db.sub_category_name=sub_data.sub_category_name
    sub_db.category_id=sub_data.category_id
    db.commit()
    db.refresh(sub_db)
    return sub_db


@sub_category_router.delete('/delete/{sub_id}', response_model=dict)
async def delete_sub_category(sub_category_id: int, db: Session = Depends(get_db)):
    sub_db = db.query(SubCategory).filter(SubCategory.id == sub_category_id).first()
    db.delete(sub_db)
    db.commit()
    return {'message': 'success deleted'}






