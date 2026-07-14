from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import engine, Base, get_db
import models, schemas, services

Base.metadata.create_all(bind=engine)
app = FastAPI()

@app.get("/students/{student_id}", response_model=schemas.StudentDetailResponse)
def get_student_detail(student_id: int, db: Session = Depends(get_db)):
    return services.get_student_detail_service(db, student_id)

@app.post("/enrollments", response_model=schemas.EnrollmentResponse, status_code=201)
def enroll_student(data: schemas.EnrollmentCreate, db: Session = Depends(get_db)):
    return services.create_enrollment_service(db, data)