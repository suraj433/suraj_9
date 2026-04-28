from fastapi import FastAPI, HTTPException  
import json
import os
import random
from datetime import datetime

app = FastAPI()
FILE = "students.json"

def read_data():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)
    
def write_data(students):
    with open(FILE, "w") as f:
        json.dump(students, f, indent=4)

@app.get("/home")
def home():
    return{"message : Welcome to Student API"}

@app.get("/students")
def get_all_students():
    return read_data()

@app.get("/show/{student_id}")
def get_student(student_id: int):
    students = read_data()
    for student in students:
        if student["id"] == student_id:
            return student
    raise HTTPException(status_code=404, detail="Student not found")

@app.post("/students")
def add_student(student: dict):
    students = read_data()
    student["id"] = random.randint(1, 1000)
    student["created_at"] = datetime.now()
    students.append(student)
    write_data(students)
    return {"message": "Student added successfully", "student_id": student["id"]}

@app.delete("/delete/{student_id}")
def delete_student(student_id: int):
    students = read_data()
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            write_data(students)
            return {"message": "Student deleted successfully"}
    raise HTTPException(status_code=404, detail="Student not found")

@app.get("/count")
def get_students_count():       
    students = read_data()
    return {"count": len(students)}