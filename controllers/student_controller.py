"""CONTROLLER (backend): request ধরে, Model দিয়ে database-এ কাজ করে, View দিয়ে response ফেরায়।"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import SessionLocal
from models.student_model import Student
from views.student_view import StudentCreate, StudentResponse, StudentUpdate

router = APIRouter(prefix="/student", tags=["Student"])


def get_db():
    db = SessionLocal()  # প্রতি request-এ একটা session, শেষে বন্ধ
    try:
        yield db
    finally:
        db.close()


def find_by_roll(db: Session, roll: str):
    student = db.query(Student).filter(Student.roll == roll).first()
    if not student:
        raise HTTPException(404, f"Student with roll {roll} not found")
    return student


# ---------- CREATE ----------
@router.post("/", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def add_student(data: StudentCreate, db: Session = Depends(get_db)):
    student = Student(**data.model_dump())
    db.add(student)
    try:
        db.commit()
    except IntegrityError:  # roll আগে থেকেই আছে
        db.rollback()
        raise HTTPException(409, f"Roll {data.roll} already exists")
    db.refresh(student)
    return student


# ---------- READ ----------
@router.get("/", response_model=list[StudentResponse])
def get_all_students(db: Session = Depends(get_db)):
    return db.query(Student).order_by(Student.id).all()


@router.get("/{roll}", response_model=StudentResponse)
def get_student(roll: str, db: Session = Depends(get_db)):
    return find_by_roll(db, roll)


# ---------- UPDATE ----------
@router.patch("/{roll}", response_model=StudentResponse)
def update_student(roll: str, data: StudentUpdate, db: Session = Depends(get_db)):
    student = find_by_roll(db, roll)
    for key, value in data.model_dump(exclude_unset=True, exclude_none=True).items():
        setattr(student, key, value)
    db.commit()
    db.refresh(student)
    return student


# ---------- DELETE ----------
@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = db.get(Student, student_id)
    if not student:
        raise HTTPException(404, "Student not found")
    db.delete(student)
    db.commit()
    return {"message": "Student Deleted Successfully"}
