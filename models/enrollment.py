from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class EnrollmentCreate(BaseModel):
    instructor_id: str
    student_id: str
    course_id: str

class Enrollment(EnrollmentCreate):
    id: Optional[str] = Field(alias="_id")
    enrolled: datetime = datetime.utcnow()

    class Config:
        populate_by_name = True
