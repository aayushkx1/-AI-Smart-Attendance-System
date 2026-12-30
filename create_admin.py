"""
Create the first administrator account.

Run this file to insert the initial admin
into the MySQL database.
"""

from getpass import getpass
from werkzeug.security import generate_password_hash

from app import create_app
from app.models import db
from app.models.admin import Admin


app = create_app()

with app.app_context():

    existing_admin = Admin.query.filter_by(
        username="admin"
    ).first()

    if existing_admin:
        print("Admin account already exists.")

    else:
        password = getpass("Enter admin password: ")
        confirm_password = getpass("Confirm admin password: ")

        if not password:
            print("Password cannot be empty.")

        elif password != confirm_password:
            print("Passwords do not match.")

        else:
            admin = Admin(
                username="admin",
                password_hash=generate_password_hash(password)
            )

            db.session.add(admin)
            db.session.commit()

            print("Admin created successfully!")
