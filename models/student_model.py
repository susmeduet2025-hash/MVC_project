"""MODEL: database-এর table (SQLAlchemy)।"""
from datetime import datetime
from sqlalchemy import Column, String, Integer, DateTime
from database import Base


class Student(Base):
    __tablename__ = "student"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)
    mail = Column(String(100), nullable=False)
    roll = Column(String(100), nullable=False, unique=True)
    session = Column(String(20), nullable=False)
    english_score = Column(Integer, nullable=False)
    math_score = Column(Integer, nullable=False)
    history_score = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
