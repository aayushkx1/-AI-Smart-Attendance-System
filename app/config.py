"""
=========================================================
AI Smart Attendance Monitoring System

File: app/config.py

Description:
Application Configuration

Author: Aayush Kumar
=========================================================
"""

import os

from dotenv import load_dotenv

# =========================================================
# Load Environment Variables
# =========================================================

load_dotenv()


class Config:
    """
    Flask Application Configuration
    """

    # =====================================================
    # Flask Configuration
    # =====================================================

    SECRET_KEY = os.getenv("SECRET_KEY")

    # =====================================================
    # Database Configuration
    # =====================================================

    DB_USER = os.getenv("DB_USER")

    DB_PASSWORD = os.getenv("DB_PASSWORD")

    DB_HOST = os.getenv("DB_HOST")

    DB_PORT = os.getenv("DB_PORT")

    DB_NAME = os.getenv("DB_NAME")

    SQLALCHEMY_DATABASE_URI = (
        f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}"
        f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # =====================================================
    # File Upload Configuration
    # =====================================================

    UPLOAD_FOLDER = os.path.join(
        "app",
        "static",
        "uploads",
        "students"
    )

    MAX_CONTENT_LENGTH = 5 * 1024 * 1024

    ALLOWED_EXTENSIONS = {
        "png",
        "jpg",
        "jpeg"
    }