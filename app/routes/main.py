"""

AI Smart Attendance Monitoring System

File: app/routes/main.py

Description:
Main Application Routes and Dynamic Admin Dashboard

"""

from datetime import date, timedelta

from flask import redirect, render_template, url_for
from flask_login import login_required
from sqlalchemy import func

from app.routes import main_bp
from app.models.student import Student
from app.models.attendance import Attendance


@main_bp.route("/")
def home():
    """Redirect users to the login page."""
    return redirect(url_for("auth.login"))


@main_bp.route("/dashboard")
@login_required
def dashboard():
    """Display the dynamic admin dashboard."""

    # Current date
    today = date.today()

    # =====================================================
    # Total Registered Students
    # =====================================================
    total_students = Student.query.count()

    # =====================================================
    # Present Students Today
    # =====================================================
    present_today = (
        Attendance.query
        .filter(
            Attendance.date == today,
            func.lower(Attendance.status) == "present"
        )
        .with_entities(
            func.count(func.distinct(Attendance.student_id))
        )
        .scalar() or 0
    )

    # =====================================================
    # Absent Students Today
    # =====================================================
    absent_today = max(total_students - present_today, 0)

    # =====================================================
    # Today's Attendance Percentage
    # =====================================================
    attendance_percentage = (
        round((present_today / total_students) * 100, 2)
        if total_students > 0
        else 0
    )

    # =====================================================
    # Recent Attendance Records
    # =====================================================
    recent_attendance = (
        Attendance.query
        .join(Student)
        .order_by(
            Attendance.date.desc(),
            Attendance.check_in_time.desc()
        )
        .limit(5)
        .all()
    )

    # =====================================================
    # Weekly Attendance Statistics
    # =====================================================
    seven_days_ago = today - timedelta(days=6)
    daily_records = (
        Attendance.query
        .with_entities(
            Attendance.date,
            func.count(func.distinct(Attendance.student_id))
        )
        .filter(
            Attendance.date >= seven_days_ago,
            Attendance.date <= today,
            func.lower(Attendance.status) == "present"
        )
        .group_by(Attendance.date)
        .all()
    )

    # Convert database records into dictionary
    attendance_data = {
        record_date: count
        for record_date, count in daily_records
    }

    # Prepare chart labels and values
    chart_labels = []
    chart_values = []
    for i in range(7):
        current_date = seven_days_ago + timedelta(days=i)
        chart_labels.append(current_date.strftime("%d %b"))
        chart_values.append(attendance_data.get(current_date, 0))

    # =====================================================
    # Render Dashboard
    # =====================================================
    return render_template(
        "dashboard/dashboard.html",
        total_students=total_students,
        present_today=present_today,
        absent_today=absent_today,
        attendance_percentage=attendance_percentage,
        recent_attendance=recent_attendance,
        chart_labels=chart_labels,
        chart_values=chart_values,
        today_date=today.strftime("%d %B %Y")
    )