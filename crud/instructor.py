from database import instructor_col
from bson import ObjectId
from fastapi import HTTPException
from models.instructor import Instructor,InstructorCreate

class InstructorCrud:

    @staticmethod
    def list():
        instructor= list(instructor_col.find())
        for i in instructor:
            i["_id"] = str(i["_id"])
        return instructor

    @staticmethod
    def create(data: InstructorCreate):
        res = instructor_col.insert_one(data.dict())
        return Instructor(id=str(res.inserted_id), **data.dict())

    @staticmethod
    def get(instructor_id: str):
        instructor = instructor_col.find_one({"_id": ObjectId(instructor_id)})
        if not instructor:
            raise HTTPException(404, "Instructor not found")
        instructor["_id"] = str(instructor["_id"])
        return instructor

    @staticmethod
    def update(instructor_id: str, data: InstructorCreate):
        result = instructor_col.update_one({"_id": ObjectId(instructor_id)}, {"$set": data.dict()})
        if result.matched_count == 0:
            raise HTTPException(404, "Instructor not found")
        updated = instructor_col.find_one({"_id": ObjectId(instructor_id)})
        updated["_id"] = str(updated["_id"])
        return updated

    @staticmethod
    def delete(instructor_id: str):
        result = instructor_col.delete_one({"_id": ObjectId(instructor_id)})
        if result.deleted_count == 0:
            raise HTTPException(404, "Instructor not found")
