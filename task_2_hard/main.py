from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .database import get_db, User, City
from pydantic import BaseModel

app = FastAPI(title="Lab 7: FastAPI + SQLAlchemy")

class UserBase(BaseModel):
    name: str
    age: int

class UserCreate(UserBase):
    pass

class UserResponse(UserBase):
    id: int
    
    class Config:
        orm_mode = True

class CityResponse(BaseModel):
    id: int
    city: str
    
    class Config:
        orm_mode = True

# Получить всех пользователей
@app.get("/users", response_model=List[UserResponse])
def get_all_users(db: Session = Depends(get_db)):
    users = db.query(User).all()
    return users

# Получить пользователя по ID
@app.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# Создать нового пользователя
@app.post("/users", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = User(**user.model_dump())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# Обновить пользователя
@app.put("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user_data: UserCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    user.name = user_data.name
    user.age = user_data.age
    db.commit()
    db.refresh(user)
    return user

# Удалить пользователя
@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    db.delete(user)
    db.commit()
    return {"message": "User deleted successfully"}

# Получить пользователей старше определенного возраста
@app.get("/users/age/{min_age}", response_model=List[UserResponse])
def get_users_older_than(min_age: int, db: Session = Depends(get_db)):
    users = db.query(User).filter(User.age > min_age).all()
    return users

# Получить все города
@app.get("/cities", response_model=List[CityResponse])
def get_cities(db: Session = Depends(get_db)):
    cities = db.query(City).all()
    return cities

# Получить пользователей с фильтрацией по имени
@app.get("/users/search/{name}", response_model=List[UserResponse])
def search_users_by_name(name: str, db: Session = Depends(get_db)):
    users = db.query(User).filter(User.name.contains(name)).all()
    return users