"""
=========================================================
AI Smart Attendance Monitoring System

File: app/__init__.py

Description:
Application Factory

Author: Aayush Kumar
=========================================================
"""

from flask import Flask
from flask_login import LoginManager

from app.config import Config
from app.models import db


# =========================================================
# Login Manager
# =========================================================

login_manager = LoginManager()

login_manager.login_view = "auth.login"
login_manager.login_message = "Please login to continue."


# =========================================================
# Application Factory
# =========================================================

def create_app():
    """
    Create and configure the Flask application.
    """

    app = Flask(__name__)

    app.config.from_object(Config)

    # -----------------------------------------
    # Initialize Database
    # -----------------------------------------

    db.init_app(app)

    # -----------------------------------------
    # Initialize Login Manager
    # -----------------------------------------

    login_manager.init_app(app)

    # -----------------------------------------
    # Import Database Models
    # -----------------------------------------

    from app.models import Admin
    from app.models import Student
    from app.models import Attendance

    # -----------------------------------------
    # Create Database Tables
    # -----------------------------------------

    with app.app_context():
        db.create_all()

    # -----------------------------------------
    # Register Main Blueprint
    # -----------------------------------------

    from app.routes.main import main_bp

    app.register_blueprint(main_bp)

    # -----------------------------------------
    # Register Authentication Blueprint
    # -----------------------------------------

    from app.auth.routes import auth_bp

    app.register_blueprint(auth_bp)

    # -----------------------------------------
    # Register Student Blueprint
    # -----------------------------------------

    from app.students.routes import students_bp

    app.register_blueprint(students_bp)

    # -----------------------------------------
    # Register Face Recognition Blueprint
    # -----------------------------------------

    from app.face.routes import face_bp

    app.register_blueprint(face_bp)

    # -----------------------------------------
    # Register Attendance Blueprint
    # -----------------------------------------

    from app.attendance import attendance_bp
    from app.attendance import routes as attendance_routes

    app.register_blueprint(attendance_bp)

    # -----------------------------------------
    # Register Reports Blueprint
    # -----------------------------------------

    from app.reports import reports_bp
    from app.reports import routes as reports_routes

    app.register_blueprint(reports_bp)

    return app


# =========================================================
# User Loader
# =========================================================

from app.models.admin import Admin


@login_manager.user_loader
def load_user(user_id):
    """
    Load logged-in administrator.
    """

    return Admin.query.get(int(user_id))