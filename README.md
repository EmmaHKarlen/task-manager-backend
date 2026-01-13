# Task Manager Backend API

A backend REST API for managing tasks with authentication and role-based access.
Built as a portfolio project for a Python backend developer position.

---

## 🚀 Features

- User registration and authentication (JWT)
- Secure login using OAuth2 password flow
- Task CRUD operations
- Task ownership & assignment
- Task status management (pending / in progress / completed)
- Filtering, pagination
- SQLite database with SQLAlchemy ORM

---

## 🛠 Tech Stack

- **Python**
- **FastAPI**
- **SQLAlchemy**
- **Pydantic**
- **JWT (python-jose)**
- **SQLite**
- **Passlib (bcrypt)**

---

## 📦 Project Structure

.
├── main.py
├── database.py
├── auth_jwt.py
├── security.py
│
├── models/
│ ├── user_db.py
│ ├── task_db.py
│ └── enums.py
│
├── schemas/
│ ├── user.py
│ └── task.py
│
└── app.db


---

## 🔐 Authentication

- JWT-based authentication
- Protected routes using `Bearer` token
- Token expiration: 30 minutes

---

## 📄 API Endpoints

### Auth & Users
- `POST /users` – Create new user
- `POST /login` – Login and receive JWT
- `GET /me` – Get current user

### Tasks
- `POST /tasks` – Create a task
- `GET /tasks` – List tasks (filter by status, pagination)
- `PUT /tasks/{id}` – Update task
- `DELETE /tasks/{id}` – Delete task

---

## ▶️ How to Run Locally

### 1. Clone the repository

git clone https://github.com/USERNAME/task-manager-backend.git
cd task-manager-backend

### 2. Create and activate a virtual environment

python -m venv venv
source venv/bin/activate
Windows:
    venv\Scripts\activate

### 3. Install dependencies

pip install -r requirements.txt

### 4. Set environment variables

Linux / macOS:
    export SECRET_KEY="your-secret-key"
    export ACCESS_TOKEN_EXPIRE_MINUTES=30
Windows (PowerShell):
    setx SECRET_KEY "your-secret-key"
    setx ACCESS_TOKEN_EXPIRE_MINUTES 30
    Restart the terminal after running `setx` on Windows.

### 5. Run the server

uvicorn main:app --reload

---

## 🌐 Access the API

- API base URL: http://127.0.0.1:8000  
- Swagger UI: http://127.0.0.1:8000/docs

---

## 👩‍💻 Author

Backend portfolio project built with FastAPI and Python.
