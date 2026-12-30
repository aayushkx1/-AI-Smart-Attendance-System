"""
=========================================================
AI Smart Attendance Monitoring System

File: app/attendance/routes.py

Description:
Routes for viewing and managing attendance records.

Author: Aayush Kumar
=========================================================
"""

from datetime import datetime

from flask import render_template, request
from flask_login import login_required

from app.models.attendance import Attendance
from app.models.student import Student

from app.attendance import attendance_bp


# =========================================================
# ATTENDANCE HOME
# =========================================================

@attendance_bp.route("/")
@login_required
def attendance_home():

    # -----------------------------------------------------
    # Get selected date
    # -----------------------------------------------------

    selected_date = request.args.get(
        "date",
        datetime.now().strftime("%Y-%m-%d")
    )


    # -----------------------------------------------------
    # Convert date string to date object
    # -----------------------------------------------------

    try:

        attendance_date = datetime.strptime(
            selected_date,
            "%Y-%m-%d"
        ).date()

    except ValueError:

        attendance_date = datetime.now().date()

        selected_date = attendance_date.strftime(
            "%Y-%m-%d"
        )


    # -----------------------------------------------------
    # Search value
    # -----------------------------------------------------

    search = request.args.get(
        "search",
        ""
    ).strip()


    # -----------------------------------------------------
    # Get attendance records for selected date
    # -----------------------------------------------------

    query = Attendance.query.filter(
        Attendance.date == attendance_date
    )


    # -----------------------------------------------------
    # Search by student name or student ID
    # -----------------------------------------------------

    if search:

        query = query.join(
            Student
        ).filter(

            (Student.full_name.ilike(
                f"%{search}%"
            ))

            |

            (Student.student_id.ilike(
                f"%{search}%"
            ))

        )


    # -----------------------------------------------------
    # Latest attendance first
    # -----------------------------------------------------

    attendance_records = query.order_by(
        Attendance.check_in_time.desc()
    ).all()


    # -----------------------------------------------------
    # Total students
    # -----------------------------------------------------

    total_students = Student.query.count()


    # -----------------------------------------------------
    # Present students
    # -----------------------------------------------------

    present_count = Attendance.query.filter_by(
        date=attendance_date,
        status="Present"
    ).count()


    # -----------------------------------------------------
    # Absent students
    # -----------------------------------------------------

    absent_count = max(
        total_students - present_count,
        0
    )


    return render_template(
        "attendance/index.html",
        attendance_records=attendance_records,
        selected_date=selected_date,
        search=search,
        total_students=total_students,
        present_count=present_count,
        absent_count=absent_count
    )