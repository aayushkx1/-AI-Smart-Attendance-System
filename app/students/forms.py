"""
=========================================================
AI Smart Attendance Monitoring System

File: app/students/forms.py

Description:
Student Forms

Author: Aayush Kumar
=========================================================
"""

from flask_wtf import FlaskForm

from flask_wtf.file import FileField
from flask_wtf.file import FileAllowed

from wtforms import (
    StringField,
    IntegerField,
    SubmitField
)

from wtforms.validators import (
    DataRequired,
    Email,
    NumberRange
)


# =========================================================
# Add Student Form
# =========================================================

class StudentForm(FlaskForm):
    """
    Student Registration Form
    """

    student_id = StringField(
        "Student ID",
        validators=[DataRequired()]
    )

    full_name = StringField(
        "Full Name",
        validators=[DataRequired()]
    )

    email = StringField(
        "Email",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    phone = StringField(
        "Phone Number",
        validators=[DataRequired()]
    )

    branch = StringField(
        "Branch",
        validators=[DataRequired()]
    )

    year = IntegerField(
        "Year",
        validators=[
            DataRequired(),
            NumberRange(min=1, max=4)
        ]
    )

    section = StringField(
        "Section",
        validators=[DataRequired()]
    )

    photo = FileField(
        "Student Photo",
        validators=[
            FileAllowed(
                ["jpg", "jpeg", "png"],
                "Images only!"
            )
        ]
    )

    submit = SubmitField(
        "Add Student"
    )


# =========================================================
# Edit Student Form
# =========================================================

class StudentEditForm(FlaskForm):
    """
    Student Update Form
    """

    full_name = StringField(
        "Full Name",
        validators=[DataRequired()]
    )

    email = StringField(
        "Email",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    phone = StringField(
        "Phone Number",
        validators=[DataRequired()]
    )

    branch = StringField(
        "Branch",
        validators=[DataRequired()]
    )

    year = IntegerField(
        "Year",
        validators=[
            DataRequired(),
            NumberRange(min=1, max=4)
        ]
    )

    section = StringField(
        "Section",
        validators=[DataRequired()]
    )

    photo = FileField(
        "Replace Photo",
        validators=[
            FileAllowed(
                ["jpg", "jpeg", "png"],
                "Images only!"
            )
        ]
    )

    submit = SubmitField(
        "Save Changes"
    )