"""
Admin Model

Stores administrator login credentials.
"""

from datetime import datetime

from flask_login import UserMixin

from app.models import db


class Admin(UserMixin, db.Model):
    """
    Admin model used for authentication.
    """

    __tablename__ = "admins"

    # Primary Key
    id = db.Column(db.Integer, primary_key=True)

    # Login username
    username = db.Column(
        db.String(50),
        unique=True,
        nullable=False,
    )

    # Hashed password
    password_hash = db.Column(
        db.String(255),
        nullable=False,
    )

    # Record creation timestamp
    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
    )

    def __repr__(self):
        """
        String representation of the Admin object.
        """
        return f"<Admin {self.username}>"