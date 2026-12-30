"""
Attendance Model

Stores daily attendance records.
"""

from datetime import datetime

from app.models import db


class Attendance(db.Model):
    """
    Database model for attendance.
    """

    __tablename__ = "attendance"

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("students.id"),
        nullable=False
    )

    date = db.Column(
        db.Date,
        nullable=False
    )

    check_in_time = db.Column(
        db.Time,
        nullable=False
    )

    status = db.Column(
        db.String(20),
        default="Present"
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    # Relationship with Student model
    student = db.relationship(
        "Student",
        backref="attendance_records"
    )

    def __repr__(self):
        return f"<Attendance {self.id}>"