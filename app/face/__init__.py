"""
=========================================================
AI Smart Attendance Monitoring System

File: app/face/__init__.py

Description:
Face Module

Author: Aayush Kumar
=========================================================
"""

from flask import Blueprint

face_bp = Blueprint(
    "face",
    __name__,
    url_prefix="/face"
)