"""
Database initialization.
"""

from flask_sqlalchemy import SQLAlchemy

# Global SQLAlchemy object.
db = SQLAlchemy()

# Import models after creating db to avoid circular imports.
from app.models.admin import Admin
from app.models.student import Student
from app.models.attendance import Attendance