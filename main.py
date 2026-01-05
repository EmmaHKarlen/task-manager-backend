from fastapi import FastAPI
from models.user import UserCreate, UserResponse


app = FastAPI()
users_db = []
user_id_counter = 1

@app.get("/")
def read_root():
    return {"message": "Hello, World!"}

@app.post("/users", response_model=UserResponse)
def create_user(user: UserCreate):
    global user_id_counter

    new_user = {
        "id": user_id_counter,
        "email": user.email
    }

    users_db.append(new_user)
    user_id_counter += 1

    return new_user

@app.get("/users", response_model=list[UserResponse])
def get_users():
    return users_db