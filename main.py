from fastapi import FastAPI
from database import SessionLocal
from model import Student
from schemas import StudentCreate

app = FastAPI()
@app.get("/")
def home ():
    return{"message" : "Hello SQLite"}

@app.post("/students")
def create_student(student: StudentCreate):
    db = SessionLocal()

    new_student = Student(
        name=student.name,
        age=student.age
    )

    db.add(new_student)
    db.commit()

    return {"message": "Student created"}

@app.get("/students")
def get_students():
    db = SessionLocal()

    students = db.query(Student).all()

    return students

@app.put("/students/{student_id}")
def update_student(student_id: int, student: StudentCreate):
    db = SessionLocal()

    existing_student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    existing_student.name = student.name
    existing_student.age = student.age

    db.commit()

    return {"message": "Student updated"}

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    db = SessionLocal()

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    db.delete(student)
    db.commit()

    return {"message": "Student deleted"}