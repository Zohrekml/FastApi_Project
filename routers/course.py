from fastapi import APIRouter, status
from models.course import Course, CourseCreate
from crud.course import CourseCrud
from crud.enrollment import EnrollmentCrud

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.get("", response_model=list[Course])
def list_courses():
    return CourseCrud.list()

@router.post("", response_model=Course, status_code=status.HTTP_201_CREATED)
def create_course(course: CourseCreate):
    return CourseCrud.create(course)

@router.get("/{course_id}", response_model=Course)
def get_course(course_id: str):
    return CourseCrud.get(course_id)

@router.put("/{course_id}", response_model=Course)
def update_course(course_id: str, course: CourseCreate):
    return CourseCrud.update(course_id, course)

@router.delete("/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_course(course_id: str):
    CourseCrud.delete(course_id)


@router.get("/instructor/{instructor_id}", response_model=list[Course])
def get_instructor_courses(instructor_id: str):
    return CourseCrud.get_courses(instructor_id)


@router.get("/student/{student_id}/", response_model=list[Course])
def get_student_courses(student_id: str):
    return EnrollmentCrud.get_courses(student_id)
