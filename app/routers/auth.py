from sqlalchemy.orm import Session
from fastapi import Depends,HTTPException,Response,APIRouter,status
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from .. import models,schemas,utils,database,oauth2

router=APIRouter(tags=["Authentication"])

@router.post("/login",response_model=schemas.Token)
def user_login(User_credentials:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(database.get_db)):
    user_query=db.query(models.Users).filter(models.Users.email==User_credentials.username).first()
    if not user_query:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="INVALID CREDENTIALS")

    if not utils.pwd_verify(User_credentials.password,user_query.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="INVALID CREDENTIALS")   
    access_token=oauth2.CREATE_ACCESS_TOKKENS({"User_id":user_query.id})
    return {"access_token":access_token,"token_type":"bearer"}




