"""
=========================================================
AI Smart Attendance Monitoring System

File: app/models/student.py

Description:
Student Database Model

Author: Aayush Kumar
=========================================================
"""

from datetime import datetime

from app.models import db


class Student(db.Model):
    """
    Database model for registered students.
    """

    __tablename__ = "students"

    # =====================================================
    # Primary Key
    # =====================================================

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # =====================================================
    # Student Information
    # =====================================================

    student_id = db.Column(
        db.String(20),
        unique=True,
        nullable=False
    )

    full_name = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    phone = db.Column(
        db.String(15),
        nullable=False
    )

    # =====================================================
    # Academic Information
    # =====================================================

    branch = db.Column(
        db.String(50),
        nullable=False
    )

    year = db.Column(
        db.Integer,
        nullable=False
    )

    section = db.Column(
        db.String(5),
        nullable=False
    )

    # =====================================================
    # Photo
    # =====================================================

    photo = db.Column(
        db.String(255)
    )

    # =====================================================
    # Record Information
    # =====================================================

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    # =====================================================
    # String Representation
    # =====================================================

    def __repr__(self):
        return f"<Student {self.student_id} - {self.full_name}>"