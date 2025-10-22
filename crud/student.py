from database import student_col
from bson import ObjectId
from fastapi import HTTPException
from models.student import Student, StudentCreate


class StudentCrud:

    @staticmethod
    def list():
        student= list(student_col.find())
        for i in student:
            i["_id"] = str(i["_id"])
        return student
    
    @staticmethod
    def create(student: StudentCreate):
        res = student_col.insert_one(student.dict())
        return Student(id=str(res.inserted_id), **student.dict())

    @staticmethod
    def get(student_id: str):
        student = student_col.find_one({"_id": ObjectId(student_id)})
        if not student:
            raise HTTPException(404, "Student not found")
        student["_id"] = str(student["_id"])
        return student
    

    @staticmethod
    def update( student_id : str, data: StudentCreate):
        result=student_col.update_one({"_id":ObjectId(student_id)},{"$set":data})
        if result.matched_count==0:
            raise HTTPException(404, "Student not found")
        updated_student=student_col.find_one({"_id":ObjectId(student_id)})
        updated_student["_id"]= str(updated_student["_id"])
        return updated_student

    @staticmethod
    def delete(student_id:str):
        result=student_col.delete_one({"_id":ObjectId(student_id)})
        if result.deleted_count == 0:
            raise HTTPException(404, "Student not found")
    






