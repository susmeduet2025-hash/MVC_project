"""VIEW (backend): data কীভাবে ভেতরে আসবে (validation) আর বাইরে যাবে (JSON)।"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, EmailStr, Field, computed_field


class StudentCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)  # " 101 " আর "101" এক হবে

    name: str = Field(min_length=1, max_length=100)
    age: int = Field(ge=18, le=30)
    mail: EmailStr
    roll: str = Field(min_length=1, max_length=100)
    session: str = Field(min_length=1, max_length=20)
    english_score: int = Field(ge=0, le=100)
    math_score: int = Field(ge=0, le=100)
    history_score: int = Field(ge=0, le=100)


class StudentUpdate(BaseModel):
    # roll বদলানো যায় না (roll দিয়েই খোঁজা হয়)
    model_config = ConfigDict(str_strip_whitespace=True)

    name: Optional[str] = Field(default=None, min_length=1, max_length=100)
    age: Optional[int] = Field(default=None, ge=18, le=30)
    mail: Optional[EmailStr] = None
    session: Optional[str] = Field(default=None, min_length=1, max_length=20)
    english_score: Optional[int] = Field(default=None, ge=0, le=100)
    math_score: Optional[int] = Field(default=None, ge=0, le=100)
    history_score: Optional[int] = Field(default=None, ge=0, le=100)


class StudentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    age: int
    mail: str
    roll: str
    session: str
    english_score: int
    math_score: int
    history_score: int
    created_at: datetime

    # average ও comment DB-তে রাখা হয় না, প্রতিবার হিসাব হয়
    @computed_field
    @property
    def average(self) -> float:
        return round((self.english_score + self.math_score + self.history_score) / 3, 2)

    @computed_field
    @property
    def comment(self) -> str:
        avg = self.average
        if avg >= 80:
            return "Excellent"
        if avg >= 70:
            return "Very Good"
        if avg >= 60:
            return "Good"
        return "Need Improvement"
