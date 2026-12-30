"""
=========================================================
AI Smart Attendance Monitoring System

File: app/students/routes.py

Description:
Student Management Routes

Author: Aayush Kumar
=========================================================
"""

import os
import shutil
import pickle

from flask import (
    render_template,
    redirect,
    url_for,
    flash,
    current_app
)

from flask_login import login_required

from werkzeug.utils import secure_filename

from app.students import students_bp

from app.students.forms import (
    StudentForm,
    StudentEditForm
)

from app.models import db
from app.models.student import Student
from app.models.attendance import Attendance


# =========================================================
# Student List
# =========================================================

@students_bp.route("/")
@login_required
def student_list():
    """
    Display all registered students.
    """

    students = Student.query.order_by(
        Student.id.desc()
    ).all()

    return render_template(
        "students/student_list.html",
        students=students
    )


# =========================================================
# View Student
# =========================================================

@students_bp.route("/view/<int:student_id>")
@login_required
def view_student(student_id):
    """
    Display complete details of a student.
    """

    student = Student.query.get_or_404(student_id)

    return render_template(
        "students/view_student.html",
        student=student
    )


# =========================================================
# Add Student
# =========================================================

@students_bp.route("/add", methods=["GET", "POST"])
@login_required
def add_student():
    """
    Register a new student.
    """

    form = StudentForm()

    if form.validate_on_submit():

        # ---------------------------------------------
        # Check Duplicate Student ID
        # ---------------------------------------------

        existing_student = Student.query.filter_by(
            student_id=form.student_id.data
        ).first()

        if existing_student:

            flash(
                "Student ID already exists.",
                "danger"
            )

            return redirect(
                url_for("students.add_student")
            )

        # ---------------------------------------------
        # Check Duplicate Email
        # ---------------------------------------------

        existing_email = Student.query.filter_by(
            email=form.email.data
        ).first()

        if existing_email:

            flash(
                "Email already registered.",
                "danger"
            )

            return redirect(
                url_for("students.add_student")
            )

        # ---------------------------------------------
        # Create Student Folder
        # ---------------------------------------------

        student_folder = os.path.join(
            current_app.config["UPLOAD_FOLDER"],
            form.student_id.data
        )

        os.makedirs(
            student_folder,
            exist_ok=True
        )

        # ---------------------------------------------
        # Upload Student Photo
        # ---------------------------------------------

        photo_path = None

        if form.photo.data:

            filename = secure_filename(
                form.photo.data.filename
            )

            extension = filename.rsplit(".", 1)[1].lower()

            filename = f"profile.{extension}"

            save_path = os.path.join(
                student_folder,
                filename
            )

            form.photo.data.save(save_path)

            photo_path = (
                f"{form.student_id.data}/{filename}"
            )

        # ---------------------------------------------
        # Create Student Object
        # ---------------------------------------------

        student = Student(

            student_id=form.student_id.data,
            full_name=form.full_name.data,
            email=form.email.data,
            phone=form.phone.data,
            branch=form.branch.data,
            year=form.year.data,
            section=form.section.data,
            photo=photo_path

        )

        # ---------------------------------------------
        # Save Student
        # ---------------------------------------------

        db.session.add(student)

        db.session.commit()

        flash(
            "Student registered successfully!",
            "success"
        )

        return redirect(
            url_for("students.student_list")
        )

    return render_template(
        "students/add_student.html",
        form=form
    )


# =========================================================
# Edit Student
# =========================================================

@students_bp.route("/edit/<int:student_id>", methods=["GET", "POST"])
@login_required
def edit_student(student_id):
    """
    Edit an existing student.
    """

    student = Student.query.get_or_404(student_id)

    form = StudentEditForm(obj=student)

    if form.validate_on_submit():

        # ---------------------------------------------
        # Check Duplicate Email
        # ---------------------------------------------

        existing_email = Student.query.filter(
            Student.email == form.email.data,
            Student.id != student.id
        ).first()

        if existing_email:

            flash(
                "Email already registered.",
                "danger"
            )

            return redirect(
                url_for(
                    "students.edit_student",
                    student_id=student.id
                )
            )

        # ---------------------------------------------
        # Update Student Details
        # ---------------------------------------------

        student.full_name = form.full_name.data

        student.email = form.email.data

        student.phone = form.phone.data

        student.branch = form.branch.data

        student.year = form.year.data

        student.section = form.section.data

        # ---------------------------------------------
        # Replace Student Photo
        # ---------------------------------------------

        if form.photo.data:

            student_folder = os.path.join(
                current_app.config["UPLOAD_FOLDER"],
                student.student_id
            )

            os.makedirs(
                student_folder,
                exist_ok=True
            )

            filename = secure_filename(
                form.photo.data.filename
            )

            extension = filename.rsplit(".", 1)[1].lower()

            filename = f"profile.{extension}"

            save_path = os.path.join(
                student_folder,
                filename
            )

            # Delete Old Photo

            if student.photo:

                old_photo = os.path.join(
                    current_app.config["UPLOAD_FOLDER"],
                    student.photo
                )

                if os.path.exists(old_photo):

                    os.remove(old_photo)

            # Save New Photo

            form.photo.data.save(save_path)

            student.photo = (
                f"{student.student_id}/{filename}"
            )

        # ---------------------------------------------
        # Commit Updated Details
        # ---------------------------------------------

        db.session.commit()

        flash(
            "Student updated successfully!",
            "success"
        )

        return redirect(
            url_for("students.student_list")
        )

    return render_template(
        "students/edit_student.html",
        form=form,
        student=student
    )


# =========================================================
# Remove Student Face Encodings
# =========================================================

def remove_student_encodings(student_id):
    """
    Remove a student's face encodings from encodings.pkl.

    Preserve encodings belonging to other students.
    Update the currently running FaceRecognizer.
    """

    # ---------------------------------------------
    # Import Face Recognition Instance
    # ---------------------------------------------

    from app.face.routes import face_recognizer

    from app.face.recognizer import ENCODING_FILE

    # ---------------------------------------------
    # Check Encoding File
    # ---------------------------------------------

    if not os.path.exists(ENCODING_FILE):

        raise FileNotFoundError(
            "Face encoding file not found."
        )

    # ---------------------------------------------
    # Read Existing Encodings
    # ---------------------------------------------

    with open(ENCODING_FILE, "rb") as file:

        data = pickle.load(file)

    if not isinstance(data, dict):

        raise ValueError(
            "Invalid face encoding file format."
        )

    encodings = data.get("encodings", [])

    student_ids = data.get("student_ids", [])

    if len(encodings) != len(student_ids):

        raise ValueError(
            "Encoding and student ID counts do not match."
        )

    # ---------------------------------------------
    # Filter Deleted Student Encodings
    # ---------------------------------------------

    remaining_encodings = []

    remaining_student_ids = []

    removed_count = 0

    for encoding, sid in zip(
        encodings,
        student_ids
    ):

        if str(sid) == str(student_id):

            removed_count += 1

        else:

            remaining_encodings.append(encoding)

            remaining_student_ids.append(sid)

    # ---------------------------------------------
    # Prepare Updated Data
    # ---------------------------------------------

    updated_data = {

        "encodings": remaining_encodings,

        "student_ids": remaining_student_ids

    }

    # ---------------------------------------------
    # Save Updated Encoding File
    # ---------------------------------------------

    temp_file = ENCODING_FILE + ".tmp"

    try:

        with open(temp_file, "wb") as file:

            pickle.dump(
                updated_data,
                file,
                protocol=pickle.HIGHEST_PROTOCOL
            )

        os.replace(
            temp_file,
            ENCODING_FILE
        )

    finally:

        if os.path.exists(temp_file):

            os.remove(temp_file)

    # ---------------------------------------------
    # Update Running Face Recognizer
    # ---------------------------------------------

    face_recognizer.known_encodings = (
        remaining_encodings
    )

    face_recognizer.known_student_ids = (
        remaining_student_ids
    )

    # ---------------------------------------------
    # Print Information
    # ---------------------------------------------

    print("\nFace encodings updated successfully.")

    print(
        "Removed encodings:",
        removed_count
    )

    print(
        "Remaining encodings:",
        len(remaining_encodings)
    )

    print(
        "Remaining students:",
        len(set(remaining_student_ids))
    )

    return removed_count


# =========================================================
# Delete Student
# =========================================================

@students_bp.route("/delete/<int:student_id>", methods=["POST"])
@login_required
def delete_student(student_id):
    """
    Delete student and associated data.

    Deletes:
    1. Student database record.
    2. Attendance records.
    3. Uploaded student photo folder.
    4. Face dataset folder.
    5. Face encodings.
    """

    # ---------------------------------------------
    # Find Student
    # ---------------------------------------------

    student = Student.query.get_or_404(student_id)

    student_code = student.student_id

    # ---------------------------------------------
    # Define Project Paths
    # ---------------------------------------------

    project_root = os.path.dirname(
        current_app.root_path
    )

    # Student Photo Folder

    upload_root = os.path.abspath(
        current_app.config["UPLOAD_FOLDER"]
    )

    student_photo_folder = os.path.join(
        upload_root,
        student_code
    )

    # Face Dataset Folder

    dataset_root = os.path.join(
        project_root,
        "datasets"
    )

    student_dataset_folder = os.path.join(
        dataset_root,
        student_code
    )

    try:

        # -----------------------------------------
        # Remove Student Face Encodings
        # -----------------------------------------

        removed_count = remove_student_encodings(
            student_code
        )

        # -----------------------------------------
        # Delete Attendance Records
        # -----------------------------------------

        Attendance.query.filter_by(
            student_id=student.id
        ).delete(
            synchronize_session=False
        )

        # -----------------------------------------
        # Delete Student From Database
        # -----------------------------------------

        db.session.delete(student)

        db.session.commit()

        # -----------------------------------------
        # Delete Uploaded Student Photos
        # -----------------------------------------

        if os.path.exists(student_photo_folder):

            shutil.rmtree(
                student_photo_folder
            )

            print(
                "Deleted student photo folder:",
                student_code
            )

        # -----------------------------------------
        # Delete Face Dataset
        # -----------------------------------------

        if os.path.exists(student_dataset_folder):

            shutil.rmtree(
                student_dataset_folder
            )

            print(
                "Deleted student dataset:",
                student_code
            )

        # -----------------------------------------
        # Success Message
        # -----------------------------------------

        flash(
            "Student, attendance records, photo, dataset "
            "and face encodings deleted successfully!",
            "success"
        )

        print(
            "\nStudent deleted successfully:",
            student_code
        )

        print(
            "Total face encodings removed:",
            removed_count
        )

    except Exception:

        db.session.rollback()

        current_app.logger.exception(
            "Error deleting student."
        )

        flash(
            "Unable to complete student deletion. "
            "Please check the application logs.",
            "danger"
        )

    return redirect(
        url_for("students.student_list")
    )