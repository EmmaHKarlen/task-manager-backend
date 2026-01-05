from fastapi import FastAPI
from models.user import UserCreate, UserResponse
from database import Base, engine, SessionLocal
from models import user_db
from security import hash_password

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, World!"}

@app.post("/users", response_model=UserResponse)
def create_user(user: UserCreate):
    db = SessionLocal()

    db_user = user_db.User(
        email=user.email,
        hashed_password=hash_password(user.password)
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    db.close()

    return db_user

@app.get("/users", response_model=list[UserResponse])
def get_users():
    db = SessionLocal()

    users = db.query(user_db.User).all()

    db.close()

    return users

@app.post("/debug")
def debug_password(user: UserCreate):
    return {
        "password_received": user.password,
        "password_length": len(user.password),
        "password_bytes": len(user.password.encode('utf-8')),
        "password_repr": repr(user.password),
        "full_user": user.dict()
    }