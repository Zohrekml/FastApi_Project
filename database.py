from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")

db = client["Starcoach"]

instructor_col = db["instructor"]
course_col = db["course"]
student_col = db["student"]
enrollment_col=db["enrollment"]