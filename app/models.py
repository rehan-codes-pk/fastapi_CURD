from .database import Base
from sqlalchemy.sql.expression import text
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.orm import relationship
from sqlalchemy import Column,Integer,String,Boolean,ForeignKey
class post(Base):
    __tablename__='posts'
    id=Column(Integer,nullable=False,primary_key=True)
    title=Column(String,nullable=False)
    content=Column(String,nullable=False)
    published=Column(Boolean,nullable=True,server_default='False')
    created_at=Column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))
    owner_id=Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),nullable=False)
    owner=relationship("Users")
class Users(Base):
    __tablename__='users'
    id=Column(Integer,nullable=False,primary_key=True)
    created_at=Column(TIMESTAMP(timezone=True),nullable= False,server_default=text("now()"))
    email=Column(String,nullable=False,unique=True)
    password=Column(String,nullable=False)
class vote(Base):
    __tablename__="votes"
    post_id=Column(Integer,ForeignKey("posts.id",ondelete="CASCADE"),nullable=False,primary_key=True)
    user_id=Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),nullable=False,primary_key=True)

