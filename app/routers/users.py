from .. import models,schemas,utils
from fastapi import HTTPException,status,Response,Depends,APIRouter
from sqlalchemy.orm import Session
from ..database import get_db

router=APIRouter(prefix="/Users",tags=["Users"])

@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schemas.Userout)
def create_user(Suser:schemas.Usercreate,db:Session=Depends(get_db)):
    Suser.password=utils.hashed(Suser.password)

    created_user=models.Users(**Suser.model_dump())
    db.add(created_user)
    db.commit()
    db.refresh(created_user)
    return created_user

@router.get("/{id}",response_model=schemas.Userout)
def get_user(id:int,db:Session=Depends(get_db)):
    user_query=db.query(models.Users).filter(models.Users.id==id).first()
    if not user_query:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"the user with id {id} does not exist in out database")
    return user_query