from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
import enum

class StatusEnum(str, enum.Enum):
    WISHLIST    = "wishlist"
    APPLIED     = "applied"
    INTERVIEWING = "interviewing"
    OFFER       = "offer"
    REJECTED    = "rejected"
    WITHDRAWN   = "withdrawn"

class User(Base):
    __tablename__ = "users"

    id         = Column(Integer, primary_key=True, index=True)
    email      = Column(String, unique=True, index=True, nullable=False)
    username   = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    applications = relationship("Application", back_populates="owner", cascade="all, delete")

class Application(Base):
    __tablename__ = "applications"

    id           = Column(Integer, primary_key=True, index=True)
    company      = Column(String, nullable=False)
    role         = Column(String, nullable=False)
    status       = Column(Enum(StatusEnum), default=StatusEnum.APPLIED, nullable=False)
    location     = Column(String)
    salary_min   = Column(Integer)
    salary_max   = Column(Integer)
    job_url      = Column(String)
    portal_username = Column(String)
    portal_password = Column(String)
    notes        = Column(Text)
    applied_date = Column(DateTime(timezone=True))
    created_at   = Column(DateTime(timezone=True), server_default=func.now())
    updated_at   = Column(DateTime(timezone=True), onupdate=func.now())

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    owner   = relationship("User", back_populates="applications")