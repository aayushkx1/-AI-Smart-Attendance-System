"""
Authentication Forms
"""

from flask_wtf import FlaskForm
from wtforms import (
    PasswordField,
    StringField,
    SubmitField
)

from wtforms.validators import (
    DataRequired,
    Length,
    EqualTo
)


class LoginForm(FlaskForm):

    username = StringField(
        "Username",
        validators=[DataRequired()]
    )

    password = PasswordField(
        "Password",
        validators=[DataRequired()]
    )

    submit = SubmitField("Login")


class UpdateUsernameForm(FlaskForm):

    username = StringField(
        "New Username",
        validators=[
            DataRequired(),
            Length(min=3, max=50)
        ]
    )

    submit = SubmitField("Update Username")


class ChangePasswordForm(FlaskForm):

    current_password = PasswordField(
        "Current Password",
        validators=[DataRequired()]
    )

    new_password = PasswordField(
        "New Password",
        validators=[
            DataRequired(),
            Length(min=8, message="Password must contain at least 8 characters.")
        ]
    )

    confirm_password = PasswordField(
        "Confirm New Password",
        validators=[
            DataRequired(),
            EqualTo(
                "new_password",
                message="Passwords do not match."
            )
        ]
    )

    submit = SubmitField("Change Password")