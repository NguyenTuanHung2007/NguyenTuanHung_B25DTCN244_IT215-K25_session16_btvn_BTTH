from pydantic import BaseModel
from typing import List

class DepartmentBase(BaseModel):
    id: int
    name: str
    class Config:
        from_attributes = True

class CourseBase(BaseModel):
    id: int
    name: str
    status: str
    class Config:
        from_attributes = True

class StudentDetailResponse(BaseModel):
    id: int
    full_name: str
    status: str
    department: DepartmentBase
    enrolled_courses: List[CourseBase]
    class Config:
        from_attributes = True

class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int

class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    course_id: int
    class Config:
        from_attributes = True