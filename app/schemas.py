from typing import Literal

from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class Postbase(BaseModel):
    title: str
    content: str
    published: bool = True
class Postcreate(Postbase):
    pass 
class Userout(BaseModel):
    id:int
    created_at:datetime
    email: EmailStr
    # class Config:
    #     orm_model=True    
    model_config = {
        "from_attributes": True
    }
class Postresponse(Postbase):
    id:int
    created_at:datetime
    owner_id:int
    owner: Userout
    # class Config:
    #     orm_mode=True #Pydantic v1.
    model_config = {
        "from_attributes": True
    }
class Postout(BaseModel):
    post:Postresponse
    votes:int
    model_config = {
            "from_attributes": True
        }
class Usercreate(BaseModel):
    email:EmailStr
    password:str

class Userlogin(BaseModel):
    email:EmailStr
    password:str
class Token(BaseModel):
    access_token:str
    token_type:str
class Tokendata(BaseModel):
    User_id:   Optional[int] =None

class vote(BaseModel):
    post_id:int
    dir:Literal [0,1]   
