from typing import List

from sqlalchemy import func
from .. import models,schemas,oauth2
from fastapi import HTTPException,status,Response,Depends,APIRouter
from sqlalchemy.orm import Session
from typing import Optional
from ..database import get_db


router=APIRouter(prefix="/posts",tags=["Posts"])

# @router.get("/",response_model=List[schemas.Postresponse])
@router.get("/",response_model=List[schemas.Postout])
def get_posts(db:Session=Depends(get_db),current_user=Depends(oauth2.get_current_user),limit:int=10,skip:int=0,search:Optional[str]=""):
    # coursor.execute("""SELECT * FROM  posts""")
    # posts=coursor.fetchall()
  # posts=db_query(models.post).filter(models.post.title.contains(search)).limit(limit).offset(skip).all()
    result=db.query(models.post,func.count(models.vote.user_id).label("votes")).join(models.vote,models.post.id==models.vote.post_id,isouter=True).group_by(models.post.id).filter(models.post.title.contains(search)).limit(limit).offset(skip).all()

    return  result
@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schemas.Postresponse)
def create_post(Spost:schemas.Postcreate,db:Session=Depends(get_db),current_user=Depends(oauth2.get_current_user)):
    # coursor.execute("""INSERT INTO posts(title,content,published)VALUES(%s,%s,%s) RETURNING *""",(new_post.title,new_post.content,new_post.published))
    # created_post=coursor.fetchone()
    # conn.commit()
    # for reference to give value one at a time
    # created_product = models.Product(
    # name=spost.name,
    # price=spost.price,
    # inventory=spost.inventory,
    # is_sale=spost.is_sale)

   
    created_post=models.post(owner_id=current_user.id,**Spost.model_dump())
    db.add(created_post)
    db.commit() 
    db.refresh(created_post)   
    return created_post
@router.get("/{id}",response_model=schemas.Postout)
def get_onepost(id:int,db:Session=Depends(get_db),current_user=Depends(oauth2.get_current_user)):
    # coursor.execute("""SELECT * FROM posts where id= %s""",(str(id),))
    # post=coursor.fetchone()
    # post_query=db.query(models.post).filter(models.post.id==id)
    # post=post_query.first()
    post=db.query(models.post,func.count(models.vote.user_id).label("votes")).join(models.vote,models.post.id==models.vote.post_id,isouter=True).group_by(models.post.id).filter(models.post.id==id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post of id {id} was not found")
    return  post
@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id:int,db:Session=Depends(get_db),current_user=Depends(oauth2.get_current_user)):
    # coursor.execute("""DELETE FROM posts WHERE id =%s  returning *""",(str(id),))
    # delete_post=coursor.fetchone()
    # conn.commit()
    post_query=db.query(models.post).filter(models.post.id==id)
    post=post_query.first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post of id {id} was not found")
    if post.owner_id!=current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="you are UNAUTHORIZED to perform the request")
    post_query.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
@router.put("/{id}",response_model=schemas.Postresponse)
def update_post(id:int,Spost:schemas.Postcreate,db:Session=Depends(get_db),current_user=Depends(oauth2.get_current_user)):
    # coursor.execute("""UPDATE posts SET title =%s,content=%s,published=%s where id= %s returning *""",(post.title,post.content,post.published,str(id)))
    # updated_post=coursor.fetchone()
    # conn.commit()
    post_query=db.query(models.post).filter(models.post.id==id)
    updated_post=post_query.first()
    if not updated_post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post of id {id} was not found")
    if updated_post.owner_id!=current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="you are UNAUTHORIZED to perform the request")    
    post_query.update(Spost.model_dump(),synchronize_session=False)
    db.commit()
    return post_query.first()

