"""Backend শুরু হয় এখান থেকে: uvicorn main:app --reload"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine
from controllers.student_controller import router
from models.course_model import Course  # noqa: F401  (table তৈরির জন্য import)
from models.student_model import Student  # noqa: F401

app = FastAPI(title="Student Management API")

# frontend (index.html) অন্য origin থেকে call করে, তাই CORS লাগে
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # shortcut: dev only, deploy করলে নির্দিষ্ট origin দাও
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(engine)  # table না থাকলে বানায়
app.include_router(router)
