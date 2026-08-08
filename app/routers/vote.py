from .. import models,schemas,oauth2
from fastapi import HTTPException,status,Response,Depends,APIRouter
from sqlalchemy.orm import Session
from ..database import get_db


router=APIRouter(prefix="/vote",tags=["VOTES"])

@router.post("/",status_code=status.HTTP_201_CREATED)
def vote_logic(vote:schemas.vote,db:Session=Depends(get_db),current_user=Depends(oauth2.get_current_user)):
    check=db.query(models.post).filter(models.post.id==vote.post_id).first()
    if not check:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"the post of id: {vote.post_id} doesn't exist")
    found=db.query(models.vote).filter(models.vote.post_id==vote.post_id,models.vote.user_id==current_user.id)
    found_vote=found.first()
    if vote.dir==1:
        if found_vote:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=f"the user {current_user.id} has already voted on post {vote.post_id}")
        to_add=models.vote(post_id=vote.post_id,user_id=current_user.id)
        db.add(to_add)
        db.commit()
        return {"message":"voted successfully"}    
    else:    
        if found_vote:
            db.delete(found_vote)
            db.commit()
        else:
            return {"message":"vote doesn't exist"}

  