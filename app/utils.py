from passlib.context import CryptContext
#bcrypt version 4.0.1 compatible with passlib pip install passlib[bcrypt]
pwd_context=CryptContext(schemes=['bcrypt'],deprecated='auto')

def hashed(password:str):
    return pwd_context.hash(password)
def pwd_verify(plain_password,hashed_password):
    return pwd_context.verify(plain_password,hashed_password)
