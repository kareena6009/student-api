from fastapi import FastAPI

app = FastAPI()

students = []

@app.get("/")
def home():
    return {"message": "Student API"}

@app.get("/students")
def get_students():
    return students

@app.post("/students")
def add_student(student: dict):
    students.append(student)
    return {"message": "Student Added"}
@app.get("/count")
def count_students():
    return {"count": len(students)}