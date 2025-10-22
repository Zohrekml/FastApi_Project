from fastapi import APIRouter, HTTPException, status
from models.enrollment import Enrollment, EnrollmentCreate
from crud.enrollment import EnrollmentCrud

router= APIRouter(prefix="/enrollments", tags=["enrollment"])


@router.get("", response_model=list[Enrollment])
def list_enrollment():
    return EnrollmentCrud.list()

@router.post("",response_model=Enrollment,status_code=status.HTTP_201_CREATED)
def create_enrollment(enrollment:EnrollmentCreate):
    result , e =EnrollmentCrud.create(enrollment.dict())
    if e:
        raise HTTPException(404, "error")
    return Enrollment(result,**enrollment.dict())

@router.delete("/{enrollment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_enrollment(enrollment_id:str):
    result=EnrollmentCrud.delete(enrollment_id)
    if not result:
        raise HTTPException(404,"enrollment not found")