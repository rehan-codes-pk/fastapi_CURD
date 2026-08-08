# pip freeze > requirements.txt
#  pip install -r requirements.txt 

from fastapi import FastAPI
# from app.routers import auth
from . import models
from .database import engine, get_db
from .routers import posts, users, auth,vote
from fastapi.middleware.cors import CORSMiddleware


# models.Base.metadata.create_all(engine)#after alembic we don't really neww it.uvicorn 
origins=["*"]
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(posts.router)
app.include_router(users.router)
app.include_router(auth.router)
app.include_router(vote.router)


@app.get("/")
def root():
    return {"message": "hello world"}
