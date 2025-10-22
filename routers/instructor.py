from fastapi import APIRouter, status
from models.instructor import Instructor, InstructorCreate
from crud.instructor import InstructorCrud

router = APIRouter(prefix="/instructors", tags=["Instructors"])

@router.get("", response_model=list[Instructor])
def list_instructors():
    return InstructorCrud.list()

@router.post("", response_model=Instructor, status_code=status.HTTP_201_CREATED)
def create_instructor(instructor: InstructorCreate):
    return InstructorCrud.create(instructor)

@router.get("/{instructor_id}", response_model=Instructor)
def get_instructor(instructor_id: str):
    return InstructorCrud.get(instructor_id)

@router.put("/{instructor_id}", response_model=Instructor)
def update_instructor(instructor_id: str, instructor: InstructorCreate):
    return InstructorCrud.update(instructor_id, instructor)

@router.delete("/{instructor_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_instructor(instructor_id: str):
    InstructorCrud.delete(instructor_id)
