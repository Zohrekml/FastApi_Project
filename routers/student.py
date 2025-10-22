from fastapi import APIRouter, status
from models.student import Student, StudentCreate
from crud.student import StudentCrud
from crud.enrollment import EnrollmentCrud

router = APIRouter(prefix="/students", tags=["Students"])

@router.get("", response_model=list[Student])
def list_students():
    return StudentCrud.list()

@router.post("", response_model=Student, status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate):
    return StudentCrud.create(student)

@router.get("/{student_id}", response_model=Student)
def get_student(student_id: str):
    return StudentCrud.get(student_id)

@router.put("/{student_id}", response_model=Student)
def update_student(student_id: str, student: StudentCreate):
    return StudentCrud.update(student_id, student)

@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: str):
    StudentCrud.delete(student_id)


@router.get("/course/{course_id}/", response_model=list[Student])
def get_course_students(course_id: str):
    return EnrollmentCrud.get_students(course_id)
