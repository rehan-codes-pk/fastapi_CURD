from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from .config import setting
# import psycopg2
# from psycopg2.extras import RealDictCursor
# import time

SQL_ALCHEMY_URL=f'postgresql://{setting.database_username}:{setting.database_password}@{setting.database_hostname}:{setting.database_port}/{setting.database_name}'
engine=create_engine(SQL_ALCHEMY_URL)
sessionlocal=sessionmaker(autoflush=False,bind=engine)
Base=declarative_base()

def get_db():
    db=sessionlocal()
    try:
        yield db
    finally:
        db.close()

# while True:
#     try:
#         conn=psycopg2.connect(host='localhost',database='fastapi',user='postgres',password='eidmubarak123',cursor_factory=RealDictCursor)
#         coursor=conn.cursor()
#         print("connnection was successful")
#         break
#     except Exception as e:
#         print ("connection was unsuccessful because of an error. details: ",e)  
#         time.sleep(2)  


