"""MODEL: database-এর table (SQLAlchemy)।"""
from sqlalchemy import Column, Integer, String
from database import Base


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100))
    description = Column(String(100))
    code = Column(String(100))
