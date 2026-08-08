# pip install python-jose[cryptography]
from jose import JWTError,jwt
from datetime import datetime,timedelta,timezone
from .import schemas,database,models
from fastapi import HTTPException,status,Depends
from sqlalchemy.orm import Session
from fastapi.security.oauth2 import OAuth2PasswordBearer
from .config import setting

oauth2_scheme=OAuth2PasswordBearer(tokenUrl="login")
SECRET_KEY=setting.secret_key
ALGORITHM=setting.algorithm
ACCESS_TOKEN_EXPIRATION_TIME=setting.access_token_expire_minutes
def CREATE_ACCESS_TOKKENS(data:dict):
    to_encode=data.copy()
    expire=datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRATION_TIME)
    to_encode.update({"exp":expire})
    encoded_jwt=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_jwt
def verify_access_token(token:str,credentials_exception):
    try:   
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        id:int=payload.get("User_id")
        if id is None:
            raise credentials_exception
        token_data= schemas.Tokendata(User_id=id) 
          
    except JWTError:
        raise credentials_exception
    return token_data   
def get_current_user(token:str=Depends(oauth2_scheme),db:Session=Depends(database.get_db)):
    credentials_exception=HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="could not validate credentials",
    headers={"WWW-AUTHENTICATE":"Bearer"})
    py_token=verify_access_token(token,credentials_exception)
    user=db.query(models.Users).filter(models.Users.id==py_token.User_id).first()

    return user 