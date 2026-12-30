"""
=========================================================
AI Smart Attendance Monitoring System

File: app/face/routes.py

Description:
Face Recognition, Automatic Attendance and
Face Dataset Collection Routes

Author: Aayush Kumar
=========================================================
"""

import os
import base64

import cv2
import numpy as np

from flask import (
    render_template,
    Response,
    request,
    jsonify,
    current_app
)

from flask_login import login_required

from app.face import face_bp
from app.face.stream import generate_frames
from app.face.recognizer import FaceRecognizer
from app.face.encoder import generate_encodings

from app.models import Student

# Automatic attendance service
from app.attendance.service import mark_attendance


# =========================================================
# Face Recognition Engine
# =========================================================

face_recognizer = FaceRecognizer()


# =========================================================
# Face Module Home
# =========================================================

@face_bp.route("/")
@login_required
def face_home():

    students = Student.query.order_by(
        Student.student_id
    ).all()

    return render_template(
        "face/index.html",
        students=students
    )


# =========================================================
# Live Webcam Stream
# =========================================================

@face_bp.route("/video_feed")
@login_required
def video_feed():

    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


# =========================================================
# Live Face Detection
# =========================================================

@face_bp.route(
    "/detect",
    methods=["POST"]
)
@login_required
def detect_face():

    try:

        data = request.get_json()

        if not data or "image" not in data:

            return jsonify({
                "success": False,
                "message": "No image received."
            }), 400

        image_data = data["image"]

        if "," in image_data:
            image_data = image_data.split(",", 1)[1]

        image_bytes = base64.b64decode(image_data)

        np_array = np.frombuffer(
            image_bytes,
            dtype=np.uint8
        )

        frame = cv2.imdecode(
            np_array,
            cv2.IMREAD_COLOR
        )

        if frame is None:

            return jsonify({
                "success": False,
                "message": "Unable to decode image."
            }), 400

        # Convert image to grayscale
        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        # Load Haar Cascade Detector
        detector = cv2.CascadeClassifier(
            cv2.data.haarcascades
            + "haarcascade_frontalface_default.xml"
        )

        # Detect faces
        faces = detector.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(80, 80)
        )

        face_data = []

        for (x, y, w, h) in faces:

            face_data.append({
                "x": int(x),
                "y": int(y),
                "width": int(w),
                "height": int(h)
            })

        return jsonify({

            "success": True,

            "face_detected": len(face_data) > 0,

            "faces": face_data

        })

    except Exception as e:

        current_app.logger.exception(
            "Face detection error"
        )

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =========================================================
# Real-Time Face Recognition + Attendance
# =========================================================

@face_bp.route(
    "/recognize",
    methods=["POST"]
)
@login_required
def recognize_face():

    try:

        data = request.get_json()

        if not data or "image" not in data:

            return jsonify({
                "success": False,
                "message": "No image received."
            }), 400

        image_data = data["image"]

        if "," in image_data:
            image_data = image_data.split(",", 1)[1]

        image_bytes = base64.b64decode(image_data)

        np_array = np.frombuffer(
            image_bytes,
            dtype=np.uint8
        )

        frame = cv2.imdecode(
            np_array,
            cv2.IMREAD_COLOR
        )

        if frame is None:

            return jsonify({
                "success": False,
                "message": "Unable to decode image."
            }), 400

        # Run Face Recognition
        recognition_results = face_recognizer.recognize(
            frame
        )

        response_faces = []

        # Process Recognition Results
        for result in recognition_results:

            top, right, bottom, left = result["face_location"]

            student_id = result["student_id"]

            student_name = None
            student = None

            # Find Student in Database
            if student_id:

                student = Student.query.filter_by(
                    student_id=student_id
                ).first()

                if student:
                    student_name = student.full_name

            # Automatic Attendance
            attendance_marked = False
            attendance_already_marked = False
            attendance_message = None
            attendance_time = None

            if result["recognized"] and student:

                attendance_result = mark_attendance(
                    student.id
                )

                attendance_marked = (
                    attendance_result["success"]
                    and not attendance_result["already_marked"]
                )

                attendance_already_marked = (
                    attendance_result["already_marked"]
                )

                attendance_message = (
                    attendance_result["message"]
                )

                attendance = (
                    attendance_result["attendance"]
                )

                if attendance:

                    attendance_time = (
                        attendance.check_in_time.strftime(
                            "%H:%M:%S"
                        )
                    )

            # Store Recognition + Attendance Result
            response_faces.append({

                "top": int(top),

                "right": int(right),

                "bottom": int(bottom),

                "left": int(left),

                "student_id": student_id,

                "student_name": student_name,

                "distance": result["distance"],

                "recognized": result["recognized"],

                "attendance_marked": attendance_marked,

                "attendance_already_marked":
                    attendance_already_marked,

                "attendance_message": attendance_message,

                "attendance_time": attendance_time

            })

        return jsonify({

            "success": True,

            "face_detected": len(response_faces) > 0,

            "faces": response_faces

        })

    except Exception as e:

        current_app.logger.exception(
            "Face recognition and attendance error"
        )

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =========================================================
# Get Dataset Status
# =========================================================

@face_bp.route(
    "/dataset_status/<int:student_id>",
    methods=["GET"]
)
@login_required
def dataset_status(student_id):

    try:

        student = Student.query.get_or_404(
            student_id
        )

        project_root = os.path.dirname(
            current_app.root_path
        )

        dataset_root = os.path.join(
            project_root,
            "datasets"
        )

        student_folder = os.path.join(
            dataset_root,
            student.student_id
        )

        count = 0

        if os.path.exists(student_folder):

            count = len([

                filename

                for filename in os.listdir(student_folder)

                if filename.lower().endswith(
                    (".jpg", ".jpeg", ".png")
                )

            ])

        total = 100

        return jsonify({

            "success": True,

            "count": count,

            "total": total,

            "complete": count >= total

        })

    except Exception as e:

        current_app.logger.exception(
            "Dataset status error"
        )

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =========================================================
# Capture Dataset Image
# =========================================================

@face_bp.route(
    "/capture/<int:student_id>",
    methods=["POST"]
)
@login_required
def capture_dataset(student_id):

    try:

        # -------------------------------------------------
        # Find Student
        # -------------------------------------------------

        student = Student.query.get_or_404(
            student_id
        )

        # -------------------------------------------------
        # Get JSON Data
        # -------------------------------------------------

        data = request.get_json()

        if not data or "image" not in data:

            return jsonify({

                "success": False,

                "message": "No image received."

            }), 400

        image_data = data["image"]

        # -------------------------------------------------
        # Remove Base64 Header
        # -------------------------------------------------

        if "," in image_data:

            image_data = image_data.split(",", 1)[1]

        # -------------------------------------------------
        # Decode Image
        # -------------------------------------------------

        image_bytes = base64.b64decode(
            image_data
        )

        np_array = np.frombuffer(
            image_bytes,
            dtype=np.uint8
        )

        frame = cv2.imdecode(
            np_array,
            cv2.IMREAD_COLOR
        )

        if frame is None:

            return jsonify({

                "success": False,

                "message": "Unable to decode image."

            }), 400

        # -------------------------------------------------
        # Convert Image to Grayscale
        # -------------------------------------------------

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        # -------------------------------------------------
        # Load Haar Cascade Detector
        # -------------------------------------------------

        detector = cv2.CascadeClassifier(
            cv2.data.haarcascades
            + "haarcascade_frontalface_default.xml"
        )

        # -------------------------------------------------
        # Detect Faces
        # -------------------------------------------------

        faces = detector.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(80, 80)
        )

        if len(faces) == 0:

            return jsonify({

                "success": False,

                "message":
                    "No face detected. Please position your face inside the camera."

            })

        # -------------------------------------------------
        # Select Largest Face
        # -------------------------------------------------

        largest_face = max(
            faces,
            key=lambda face: face[2] * face[3]
        )

        x, y, w, h = largest_face

        # -------------------------------------------------
        # Add Padding
        # -------------------------------------------------

        padding = 20

        x1 = max(0, x - padding)

        y1 = max(0, y - padding)

        x2 = min(
            frame.shape[1],
            x + w + padding
        )

        y2 = min(
            frame.shape[0],
            y + h + padding
        )

        # -------------------------------------------------
        # Crop Face
        # -------------------------------------------------

        face_image = frame[
            y1:y2,
            x1:x2
        ]

        if face_image.size == 0:

            return jsonify({

                "success": False,

                "message": "Unable to crop detected face."

            })

        # -------------------------------------------------
        # Resize Face Image
        # -------------------------------------------------

        face_image = cv2.resize(
            face_image,
            (224, 224)
        )

        # -------------------------------------------------
        # Dataset Directory
        # -------------------------------------------------

        project_root = os.path.dirname(
            current_app.root_path
        )

        dataset_root = os.path.join(
            project_root,
            "datasets"
        )

        student_folder = os.path.join(
            dataset_root,
            student.student_id
        )

        # -------------------------------------------------
        # Create Student Folder
        # -------------------------------------------------

        os.makedirs(
            student_folder,
            exist_ok=True
        )

        # -------------------------------------------------
        # Count Existing Images
        # -------------------------------------------------

        existing_images = [

            filename

            for filename in os.listdir(
                student_folder
            )

            if filename.lower().endswith(
                (".jpg", ".jpeg", ".png")
            )

        ]

        count = len(existing_images)

        # -------------------------------------------------
        # Maximum Dataset Size
        # -------------------------------------------------

        if count >= 100:

            return jsonify({

                "success": False,

                "message":
                    "Dataset already contains 100 images.",

                "count": count,

                "total": 100,

                "complete": True

            })

        # -------------------------------------------------
        # Generate Next Filename
        # -------------------------------------------------

        image_number = count + 1

        filename = f"{image_number:03d}.jpg"

        filepath = os.path.join(
            student_folder,
            filename
        )

        # -------------------------------------------------
        # Save Image
        # -------------------------------------------------

        saved = cv2.imwrite(
            filepath,
            face_image
        )

        if not saved:

            return jsonify({

                "success": False,

                "message": "Failed to save image."

            }), 500

        # -------------------------------------------------
        # Update Dataset Count
        # -------------------------------------------------

        new_count = count + 1

        complete = new_count >= 100

        # -------------------------------------------------
        # AUTOMATIC FACE ENCODING GENERATION
        # -------------------------------------------------

        encoding_updated = False

        total_encodings = 0

        if complete:

            try:

                current_app.logger.info(
                    f"Dataset completed for {student.student_id}."
                )

                current_app.logger.info(
                    "Generating face encodings..."
                )

                # Generate encodings for all students
                generated_encodings, generated_student_ids = (
                    generate_encodings()
                )

                # Verify generated data
                if not generated_encodings:

                    raise ValueError(
                        "No valid face encodings were generated."
                    )

                if len(generated_encodings) != len(generated_student_ids):

                    raise ValueError(
                        "Encoding and student ID counts do not match."
                    )

                # -------------------------------------------------
                # Reload updated encodings
                # -------------------------------------------------

                reload_success = face_recognizer.load_encodings()

                if not reload_success:

                    raise ValueError(
                        "Failed to reload updated face encodings."
                    )

                # -------------------------------------------------
                # Verify newly registered student
                # -------------------------------------------------

                if str(student.student_id) not in [
                    str(sid)
                    for sid in face_recognizer.known_student_ids
                ]:

                    raise ValueError(
                        f"Face encodings for student "
                        f"{student.student_id} were not found."
                    )

                # -------------------------------------------------
                # Encoding Update Successful
                # -------------------------------------------------

                encoding_updated = True

                total_encodings = len(
                    face_recognizer.known_encodings
                )

                current_app.logger.info(
                    "Face encodings updated successfully."
                )

                current_app.logger.info(
                    f"Total encodings: {total_encodings}"
                )

            except Exception as e:

                current_app.logger.exception(
                    "Automatic face encoding generation failed."
                )

                return jsonify({

                    "success": False,

                    "message":
                        "Dataset saved, but face encoding generation failed.",

                    "error": str(e),

                    "count": new_count,

                    "total": 100,

                    "complete": True,

                    "encoding_updated": False

                }), 500

        # -------------------------------------------------
        # Return Capture Result
        # -------------------------------------------------

        return jsonify({

            "success": True,

            "message":
                "Face image captured successfully."
                if not complete
                else "Dataset completed! Face encodings generated successfully.",

            "filename": filename,

            "count": new_count,

            "total": 100,

            "complete": complete,

            "encoding_updated": encoding_updated,

            "total_encodings": total_encodings

        })

    except Exception as e:

        current_app.logger.exception(
            "Dataset capture error"
        )

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500