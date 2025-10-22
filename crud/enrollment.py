from database import enrollment_col,course_col,student_col,instructor_col
from bson import ObjectId
from fastapi import HTTPException
from models.enrollment import Enrollment, EnrollmentCreate
from datetime import datetime

class EnrollmentCrud:

    @staticmethod
    def list():
        enrollment= list(enrollment_col.find())
        for e in enrollment:
            e["_id"] = str(e["_id"])
        return enrollment 



    @staticmethod
    def create(enrollment: EnrollmentCreate):
        # course
        if not course_col.find_one({"_id": ObjectId(enrollment.course_id)}):
            raise HTTPException(status_code=404, detail="Course not found")

        # student
        if not student_col.find_one({"_id": ObjectId(enrollment.student_id)}):
            raise HTTPException(status_code=404, detail="Student not found")
        existing = enrollment_col.find_one({
            "student_id": enrollment.student_id,
            "course_id": enrollment.course_id
        })
        if existing:
            raise HTTPException(status_code=400, detail="Student already enrolled")
        data = enrollment.dict()
        data["enrolled"] = datetime.utcnow()
        res = enrollment_col.insert_one(data)
        return Enrollment(id=str(res.inserted_id), **data)






    @staticmethod
    def delete(enrollment_id: str):
        result = enrollment_col.delete_one({"_id": ObjectId(enrollment_id)})
        if result.deleted_count == 0:
            raise HTTPException(404, "Enrollment not found")
        

    @staticmethod
    def get_courses(student_id: str):
        enrollments = list(enrollment_col.find({"student_id": student_id}))
        if not enrollments:
            raise HTTPException(status_code=404, detail="No courses found for this student")
        course_ids = [ObjectId(e["course_id"]) for e in enrollments if "course_id" in e]
        courses = list(course_col.find({"_id": {"$in": course_ids}}))
        for c in courses:
            c["_id"] = str(c["_id"])
        return courses

    @staticmethod
    def get_students(course_id: str):
        enrollments = list(enrollment_col.find({"course_id": course_id}))
        if not enrollments:
            raise HTTPException(status_code=404, detail="No students found for this course")
        student_ids = [ObjectId(e["student_id"]) for e in enrollments if "student_id" in e]
        students = list(student_col.find({"_id": {"$in": student_ids}}))
        for s in students:
            s["_id"] = str(s["_id"])
        return students