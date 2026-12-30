"""
=========================================================
AI Smart Attendance Monitoring System

File: app/attendance/service.py

Description:
Attendance business logic.

This file handles:
- Checking whether attendance already exists
- Marking a student present
- Preventing duplicate attendance
- Returning attendance information

Author: Aayush Kumar
=========================================================
"""

from datetime import datetime

from app.models import db
from app.models.attendance import Attendance


# =========================================================
# Mark Attendance
# =========================================================

def mark_attendance(student_id):
    """
    Mark a student as present for today.

    Parameters:
        student_id:
            Database ID of the student.

    Returns:
        Dictionary containing:
            success
            already_marked
            message
            attendance
    """

    # -----------------------------------------------------
    # Get current local date and time
    # -----------------------------------------------------

    now = datetime.now()

    today = now.date()
    current_time = now.time()


    # -----------------------------------------------------
    # Check whether attendance already exists
    # -----------------------------------------------------

    existing_attendance = Attendance.query.filter_by(
        student_id=student_id,
        date=today
    ).first()


    # -----------------------------------------------------
    # Student already marked
    # -----------------------------------------------------

    if existing_attendance:

        return {
            "success": True,
            "already_marked": True,
            "message": "Attendance already marked for today.",
            "attendance": existing_attendance
        }


    # -----------------------------------------------------
    # Create new attendance record
    # -----------------------------------------------------

    attendance = Attendance(
        student_id=student_id,
        date=today,
        check_in_time=current_time,
        status="Present"
    )


    # -----------------------------------------------------
    # Save to database
    # -----------------------------------------------------

    try:

        db.session.add(attendance)

        db.session.commit()


        return {
            "success": True,
            "already_marked": False,
            "message": "Attendance marked successfully.",
            "attendance": attendance
        }


    except Exception as e:

        # -------------------------------------------------
        # Roll back failed database transaction
        # -------------------------------------------------

        db.session.rollback()


        print(
            "❌ Attendance database error:",
            e
        )


        return {
            "success": False,
            "already_marked": False,
            "message": "Failed to mark attendance.",
            "attendance": None
        }


# =========================================================
# Get Today's Attendance
# =========================================================

def get_today_attendance(student_id):
    """
    Get today's attendance record for a student.

    Returns:
        Attendance object or None.
    """

    today = datetime.now().date()


    return Attendance.query.filter_by(
        student_id=student_id,
        date=today
    ).first()