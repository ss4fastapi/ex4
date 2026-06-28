from typing import List, Dict, Any
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator
import re

app = FastAPI()

students_db: List[Dict[str, Any]] = [
    {
        "id": 1,
        "full_name": "Nguyen Van B",
        "email": "existing@gmail.com",
        "age": 22,
        "course": "python",
        "phone": "0123456789"
    }
]

class StudentCreate(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: str
    age: int
    course: str
    phone: str

    @field_validator("full_name")
    @classmethod
    def validate_full_name(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Họ tên không được để trống")
        return v

    @field_validator("email")
    @classmethod
    def validate_email(cls, v: str) -> str:
        # Check standard email pattern
        email_regex = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not re.match(email_regex, v):
            raise ValueError("Email không đúng định dạng")
        return v

@app.post("/students")
def create_student(student: StudentCreate):
    # Check duplicate email
    for s in students_db:
        if s["email"] == student.email:
            raise HTTPException(status_code=400, detail="Email đã tồn tại trong hệ thống")
            
    # Add new student
    new_student = student.model_dump()
    new_student["id"] = len(students_db) + 1
    students_db.append(new_student)
    
    return new_student
