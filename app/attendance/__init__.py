"""
=========================================================
AI Smart Attendance Monitoring System

File: app/attendance/__init__.py

Description:
Attendance module initialization.

Author: Aayush Kumar
=========================================================
"""

from flask import Blueprint


attendance_bp = Blueprint(
    "attendance",
    __name__,
    url_prefix="/attendance"
)