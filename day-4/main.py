from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

class User(BaseModel):
    name: str
    age: Optional[int] = None

users = {
    1: {"name": "Bala", "age": 21},
    2: {"name": "John", "age": 25}
}

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}


@app.get("/about")
def about():
    return {"message": "This is a simple FastAPI application"}


@app.get("/users/{user_id}")
def get_user(user_id: int, details: bool = False):

    # Check for invalid ID
    if user_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="User ID must be greater than 0"
        )

    # Check if the user exists
    if user_id not in users:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user = users[user_id]

    if details:
        return {
            "id": user_id,
            "name": user["name"],
            "age": user["age"]
        }

    return {
        "id": user_id,
        "name": user["name"]
    }


@app.post("/users")
def create_user(user: User):

    new_id = max(users.keys()) + 1

    users[new_id] = {
        "name": user.name,
        "age": user.age
    }

    return {
        "message": "User created successfully",
        "id": new_id,
        "user": users[new_id]
    }


@app.put("/users/{user_id}")
def update_user(user_id: int, user: User):

    if user_id not in users:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    users[user_id] = {
        "name": user.name,
        "age": user.age
    }

    return {
        "message": "User updated successfully",
        "user": users[user_id]
    }

#py -m uvicorn main:app --reload