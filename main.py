from fastapi import FastAPI
from routers import instructor, course, student, enrollment

app = FastAPI(title="StarCoach")

app.include_router(instructor.router)
app.include_router(course.router)
app.include_router(student.router)
app.include_router(enrollment.router)


