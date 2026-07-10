'''from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def home():
    return {"message": "Hello, this is my backend!"}

from pydantic import BaseModel
 
class LoginRequest(BaseModel):
    username: str
    password: str
 
@app.post("/login")
def login(data: LoginRequest):
    if data.username == "admin" and data.password == "1234":
        return {"status": "success", "message": "Login successful"}
    else:
        return {"status": "failed", "message": "Invalid credentials"}
'''

from fastapi import FastAPI
from pydantic import BaseModel
from database import engine, SessionLocal, Base
from models import User
 
Base.metadata.create_all(bind=engine)
 
app = FastAPI()
 
@app.get("/")
def home():
    return {"message": "Hello, this is my backend!"}

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

from fastapi import Depends
from sqlalchemy.orm import Session
 
class LoginRequest(BaseModel):
    username: str
    password: str
 
@app.post("/login")
def login(data: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == data.username).first()
    if user and verify_password(data.password, user.password):
        return {"status": "success", "message": "Login successful"}
    return {"status": "failed", "message": "Invalid credentials"}

@app.get("/debug/users")
def debug_users(db: Session = Depends(get_db)):
    users = db.query(User).all()
    return [{"username": u.username, "password": u.password} for u in users]

class RegisterRequest(BaseModel):
    username: str
    password: str
 
from auth import hash_password, verify_password
 
@app.post("/register")
def register(data: RegisterRequest, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.username == data.username).first()
    if existing_user:
        return {"status": "failed", "message": "Username already exists"}
 
    hashed_pw = hash_password(data.password)
    new_user = User(username=data.username, password=hashed_pw)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
 
    return {"status": "success", "message": "User registered successfully"}