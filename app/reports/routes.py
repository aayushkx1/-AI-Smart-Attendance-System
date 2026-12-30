"""
Attendance Reports Routes
"""

import csv
import io

from datetime import datetime

from flask import render_template, request, Response
from flask_login import login_required
from sqlalchemy import func

from app.reports import reports_bp
from app.models.student import Student
from app.models.attendance import Attendance


# =====================================================
# REPORTS HOME
# =====================================================

@reports_bp.route("/")
@login_required
def reports_home():

    today = datetime.now().date()
    default_start = today.replace(day=1)

    start_date = request.args.get(
        "start_date",
        default_start.strftime("%Y-%m-%d")
    )

    end_date = request.args.get(
        "end_date",
        today.strftime("%Y-%m-%d")
    )

    search = request.args.get("search", "").strip()

    # Validate dates
    try:

        start = datetime.strptime(
            start_date, "%Y-%m-%d"
        ).date()

        end = datetime.strptime(
            end_date, "%Y-%m-%d"
        ).date()

        if start > end:
            raise ValueError

    except ValueError:

        start = default_start
        end = today

        start_date = start.strftime("%Y-%m-%d")
        end_date = today.strftime("%Y-%m-%d")

    # Count attendance days
    total_days = (
        Attendance.query
        .filter(
            Attendance.date >= start,
            Attendance.date <= end
        )
        .with_entities(
            func.count(func.distinct(Attendance.date))
        )
        .scalar()
    ) or 0

    # Get students
    student_query = Student.query

    if search:

        student_query = student_query.filter(
            (Student.full_name.ilike(f"%{search}%")) |
            (Student.student_id.ilike(f"%{search}%"))
        )

    students = student_query.order_by(
        Student.full_name
    ).all()

    # Get present attendance counts
    attendance_counts = dict(
        Attendance.query
        .with_entities(
            Attendance.student_id,
            func.count(Attendance.id)
        )
        .filter(
            Attendance.date >= start,
            Attendance.date <= end,
            Attendance.status == "Present"
        )
        .group_by(
            Attendance.student_id
        )
        .all()
    )

    report_records = []

    for student in students:

        present_days = attendance_counts.get(
            student.id, 0
        )

        absent_days = max(
            total_days - present_days, 0
        )

        percentage = (
            round((present_days / total_days) * 100, 2)
            if total_days > 0 else 0
        )

        report_records.append({
            "student": student,
            "present_days": present_days,
            "absent_days": absent_days,
            "percentage": percentage
        })

    # Summary statistics
    total_students = len(students)

    total_present = sum(
        record["present_days"]
        for record in report_records
    )

    average_percentage = (
        round(
            sum(record["percentage"] for record in report_records)
            / total_students,
            2
        )
        if total_students else 0
    )

    return render_template(
        "reports/index.html",
        report_records=report_records,
        total_students=total_students,
        total_days=total_days,
        total_present=total_present,
        average_percentage=average_percentage,
        start_date=start_date,
        end_date=end_date,
        search=search
    )


# =====================================================
# EXPORT REPORT TO CSV
# =====================================================

@reports_bp.route("/export")
@login_required
def export_reports():

    today = datetime.now().date()
    default_start = today.replace(day=1)

    start_date = request.args.get(
        "start_date",
        default_start.strftime("%Y-%m-%d")
    )

    end_date = request.args.get(
        "end_date",
        today.strftime("%Y-%m-%d")
    )

    search = request.args.get("search", "").strip()

    # Validate dates
    try:

        start = datetime.strptime(
            start_date, "%Y-%m-%d"
        ).date()

        end = datetime.strptime(
            end_date, "%Y-%m-%d"
        ).date()

        if start > end:
            raise ValueError

    except ValueError:

        start = default_start
        end = today

    # Count attendance days
    total_days = (
        Attendance.query
        .filter(
            Attendance.date >= start,
            Attendance.date <= end
        )
        .with_entities(
            func.count(func.distinct(Attendance.date))
        )
        .scalar()
    ) or 0

    # Get students
    student_query = Student.query

    if search:

        student_query = student_query.filter(
            (Student.full_name.ilike(f"%{search}%")) |
            (Student.student_id.ilike(f"%{search}%"))
        )

    students = student_query.order_by(
        Student.full_name
    ).all()

    # Create CSV file
    output = io.StringIO()

    writer = csv.writer(output)

    writer.writerow([
        "Student ID",
        "Student Name",
        "Present Days",
        "Absent Days",
        "Attendance Percentage"
    ])

    # Add student records
    for student in students:

        present_days = Attendance.query.filter(
            Attendance.student_id == student.id,
            Attendance.date >= start,
            Attendance.date <= end,
            Attendance.status == "Present"
        ).count()

        absent_days = max(
            total_days - present_days, 0
        )

        percentage = (
            round((present_days / total_days) * 100, 2)
            if total_days > 0 else 0
        )

        writer.writerow([
            student.student_id,
            student.full_name,
            present_days,
            absent_days,
            percentage
        ])

    # Send file to browser
    response = Response(
        output.getvalue().encode("utf-8-sig"),
        mimetype="text/csv"
    )

    response.headers["Content-Disposition"] = (
        "attachment; filename=attendance_report.csv"
    )

    return response