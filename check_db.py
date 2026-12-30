"""Python file থেকে database check: backend folder-এ গিয়ে `python check_db.py` চালাও।
Backend (uvicorn) চালু না থাকলেও চলে, শুধু MySQL চালু থাকলেই হয়।"""
from database import SessionLocal, DATABASE_URL
from models.student_model import Student

print("Database:", DATABASE_URL.split("@")[-1])
db = SessionLocal()
students = db.query(Student).order_by(Student.id).all()
print(f"মোট student: {len(students)}")
for s in students:
    print(f"  id={s.id}  roll={s.roll}  {s.name}  age={s.age}  {s.mail}  "
          f"session={s.session}  marks={s.english_score}/{s.math_score}/{s.history_score}")
db.close()
