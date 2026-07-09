from fastapi import FastAPI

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
 