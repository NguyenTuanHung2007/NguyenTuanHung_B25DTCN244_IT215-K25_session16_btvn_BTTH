from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models import Student, Department, Course, Enrollment
from schemas import EnrollmentCreate

def get_student_detail_service(db: Session, student_id: int):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    dept = db.query(Department).filter(Department.id == student.department_id).first()
    
    courses = db.query(Course).join(Enrollment, Enrollment.course_id == Course.id)\
        .filter(Enrollment.student_id == student_id).all()
    
    return {
        "id": student.id,
        "full_name": student.full_name,
        "status": student.status,
        "department": dept,
        "enrolled_courses": courses
    }

def create_enrollment_service(db: Session, data: EnrollmentCreate):
    student = db.query(Student).filter(Student.id == data.student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    if student.status != "ACTIVE":
        raise HTTPException(status_code=400, detail="Student is INACTIVE")
    
    course = db.query(Course).filter(Course.id == data.course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    if course.status != "OPEN":
        raise HTTPException(status_code=400, detail="Course is CLOSED")
    
    exists = db.query(Enrollment).filter(
        Enrollment.student_id == data.student_id,
        Enrollment.course_id == data.course_id
    ).first()
    if exists:
        raise HTTPException(status_code=400, detail="Student already enrolled in this course")
    
    new_enrollment = Enrollment(student_id=data.student_id, course_id=data.course_id)
    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)
    return new_enrollment