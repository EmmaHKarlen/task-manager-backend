from fastapi import FastAPI
from models.user import UserCreate, UserResponse


app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, World!"}

@app.post("/users", response_model=UserResponse)
def create_user(user: UserCreate):
    fake_user = {
        "id": 1,
        "email": user.email
    }
    return fake_user
