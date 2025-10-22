from database import course_col
from bson import ObjectId
from fastapi import HTTPException
from models.course import Course, CourseCreate


class CourseCrud:

    @staticmethod
    def list():
        course= list(course_col.find())
        for i in course:
            i["_id"] = str(i["_id"])
        return course

    @staticmethod
    def create(data: CourseCreate):
        res = course_col.insert_one(data.dict())
        return Course(id=str(res.inserted_id), **data.dict())

    @staticmethod
    def get(course_id: str):
        course = course_col.find_one({"_id": ObjectId(course_id)})
        if not course:
            raise HTTPException(404, "Course not found")
        course["_id"] = str(course["_id"])
        return course

    @staticmethod
    def update(course_id: str, data: CourseCreate):
        result = course_col.update_one({"_id": ObjectId(course_id)}, {"$set": data.dict()})
        if result.matched_count == 0:
            raise HTTPException(404, "Course not found")
        updated = course_col.find_one({"_id": ObjectId(course_id)})
        updated["_id"] = str(updated["_id"])
        return updated


    @staticmethod
    def delete(course_id: str):
        result = course_col.delete_one({"_id": ObjectId(course_id)})
        if result.deleted_count == 0:
            raise HTTPException(404, "Course not found")
     
     
    @staticmethod
    def get_courses(instructor_id: str):
        courses = list(course_col.find({"instructor_id": instructor_id}))
        if not courses:
            raise HTTPException(status_code=404, detail="No courses found for this instructor")
        for c in courses:
            c["_id"] = str(c["_id"])
        return courses