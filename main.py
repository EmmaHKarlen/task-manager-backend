from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.middleware.cors import CORSMiddleware
from schemas.user import UserCreate, UserResponse
from schemas.task import TaskCreate, TaskResponse, TaskUpdate
from database import Base, engine, get_db
from models import user_db, task_db
from models.enums import TaskStatus
from security import hash_password, verify_password
from auth_jwt import create_access_token, get_current_user
from sqlalchemy import or_
from typing import Optional

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Hello, World!"}

@app.post("/users", response_model=UserResponse)
def create_user(user: UserCreate, db = Depends(get_db)):
    db_user = user_db.User(
        email=user.email,
        hashed_password=hash_password(user.password)
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user

@app.get("/users", response_model=list[UserResponse])
def get_users(db = Depends(get_db)):
    users = db.query(user_db.User).all()

    return users

@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db = Depends(get_db)):
    user = db.query(user_db.User).filter(user_db.User.email == form_data.username).first()

    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    access_token = create_access_token(data={"sub": str(user.id)})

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

@app.post("/tasks", response_model=TaskResponse)
def create_task(task: TaskCreate, current_user = Depends(get_current_user), db = Depends(get_db)):
    if task.assignee_id is not None:
        assignee = db.query(user_db.User).filter(user_db.User.id == task.assignee_id).first()
        if not assignee:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Assignee not found") 
        assignee_id = assignee.id 
    else:
        assignee_id = current_user.id
    
    db_task = task_db.Task(
        owner_id=current_user.id,
        status=TaskStatus.PENDING,
        title=task.title,
        description=task.description,
        assignee_id = assignee_id,
        due_date=task.due_date,
    )

    db.add(db_task)
    db.commit()
    db.refresh(db_task)

    return db_task

@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks(status: Optional[TaskStatus] = None, limit: int = 10, offset: int = 0, current_user = Depends(get_current_user), db = Depends(get_db)):
    query = db.query(task_db.Task).filter(or_(task_db.Task.owner_id == current_user.id, task_db.Task.assignee_id == current_user.id))
    if status is not None:
        query = query.filter(task_db.Task.status == status)
    query = query.offset(offset).limit(limit)
    tasks = query.all()
    
    return tasks

@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task_update: TaskUpdate, current_user = Depends(get_current_user), db = Depends(get_db)):
    task = db.query(task_db.Task).filter(task_db.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task ID not found")
    if task.owner_id != current_user.id and task.assignee_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to update this task")
    if task_update.assignee_id is not None:
        assignee = db.query(user_db.User).filter(user_db.User.id == task_update.assignee_id).first()
        if not assignee:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Assignee not found") 

    if task_update.title is not None:
        task.title = task_update.title
    if task_update.description is not None:
        task.description = task_update.description
    if task_update.status is not None:
        task.status = task_update.status
    if task_update.due_date is not None:
        task.due_date = task_update.due_date
        
    db.commit()
    db.refresh(task)
    return task      

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, current_user = Depends(get_current_user), db = Depends(get_db)):
    task = db.query(task_db.Task).filter(task_db.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task ID not found")
    if task.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to delete this task")
    db.delete(task)
    db.commit()

    
    
