from fastapi import FastAPI, Depends
from models.user import UserCreate, UserResponse
from database import Base, engine, SessionLocal
from models import user_db
from security import hash_password, verify_password
from models.auth import LoginRequest
from auth_jwt import create_access_token, get_current_user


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

@app.post("/login")
def login(data: LoginRequest):
    db = SessionLocal()

    user = db.query(user_db.User).filter(user_db.User.email == data.email).first()

    db.close()

    if not user or not verify_password(data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    access_token = create_access_token(data={"sub": user.email})

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

@app.get("/me")
def read_current_user(current_user = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "email": current_user.email
    }