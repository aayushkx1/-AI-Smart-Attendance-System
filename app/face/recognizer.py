"""
=========================================================
AI Smart Attendance Monitoring System

File: app/face/recognizer.py

Description:
Real-time face recognition using face_recognition.

Author: Aayush Kumar
=========================================================
"""

import os
import pickle

import cv2
import numpy as np
import face_recognition


# =========================================================
# Paths
# =========================================================

BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../..")
)

ENCODING_FILE = os.path.join(
    BASE_DIR,
    "encodings",
    "encodings.pkl"
)


# =========================================================
# Face Recognizer
# =========================================================

class FaceRecognizer:

    def __init__(self):

        self.known_encodings = []
        self.known_student_ids = []

        # Recognition settings
        self.threshold = 0.48
        self.margin_threshold = 0.04
        self.top_matches = 5

        self.load_encodings()

    # =====================================================
    # Load Encodings Safely
    # =====================================================

    def load_encodings(self):

        if not os.path.exists(ENCODING_FILE):
            print("Encoding file not found:", ENCODING_FILE)
            return False

        try:

            with open(ENCODING_FILE, "rb") as file:
                data = pickle.load(file)

            if not isinstance(data, dict):
                print("Invalid encoding file format.")
                return False

            encodings = data.get("encodings", [])
            student_ids = data.get("student_ids", [])

            # Validate data
            if len(encodings) != len(student_ids):
                print("Encoding data mismatch.")
                return False

            if not encodings:
                print("No face encodings found.")
                return False

            # Validate encoding dimensions
            validated_encodings = []

            for encoding in encodings:

                encoding = np.asarray(
                    encoding,
                    dtype=np.float64
                )

                if encoding.shape != (128,):
                    print("Invalid face encoding detected.")
                    return False

                if not np.all(np.isfinite(encoding)):
                    print("Non-finite values detected in encoding.")
                    return False

                validated_encodings.append(encoding)

            # Update stored encodings
            self.known_encodings = validated_encodings
            self.known_student_ids = list(student_ids)

            print("\nFace encodings loaded successfully.")

            print(
                "Total encodings:",
                len(self.known_encodings)
            )

            print(
                "Registered students:",
                len(set(self.known_student_ids))
            )

            return True

        except Exception as e:

            print("Error loading face encodings:", e)
            return False

    # =====================================================
    # Find Best Student Match
    # =====================================================

    def find_best_match(self, face_encoding):

        if not self.known_encodings:
            return None, None, False

        distances = face_recognition.face_distance(
            self.known_encodings,
            face_encoding
        )

        student_scores = {}

        # Group distances student-wise
        for student_id, distance in zip(
            self.known_student_ids,
            distances
        ):

            student_scores.setdefault(
                student_id,
                []
            ).append(float(distance))

        # Calculate score for each student
        for student_id in student_scores:

            student_distances = sorted(
                student_scores[student_id]
            )

            closest_distances = student_distances[
                :self.top_matches
            ]

            student_scores[student_id] = float(
                np.mean(closest_distances)
            )

        # Sort students by their scores
        sorted_scores = sorted(
            student_scores.items(),
            key=lambda item: item[1]
        )

        if not sorted_scores:
            return None, None, False

        best_student_id, best_distance = sorted_scores[0]

        second_distance = (
            sorted_scores[1][1]
            if len(sorted_scores) > 1
            else 1.0
        )

        # Recognition conditions
        recognized = (
            best_distance <= self.threshold
            and (
                second_distance - best_distance
                >= self.margin_threshold
            )
        )

        if not recognized:
            return None, best_distance, False

        return best_student_id, best_distance, True

    # =====================================================
    # Recognize Faces
    # =====================================================

    def recognize(self, frame):

        results = []

        if not self.known_encodings:
            return results

        scale = 0.5

        small_frame = cv2.resize(
            frame,
            None,
            fx=scale,
            fy=scale,
            interpolation=cv2.INTER_AREA
        )

        rgb_small_frame = cv2.cvtColor(
            small_frame,
            cv2.COLOR_BGR2RGB
        )

        rgb_small_frame = np.ascontiguousarray(
            rgb_small_frame
        )

        # Detect faces
        face_locations = face_recognition.face_locations(
            rgb_small_frame,
            model="hog"
        )

        if not face_locations:
            return results

        try:

            face_encodings = face_recognition.face_encodings(
                rgb_small_frame,
                face_locations,
                num_jitters=1
            )

        except Exception as e:

            print("Face encoding error:", e)
            return results

        # Process each detected face
        for face_location, face_encoding in zip(
            face_locations,
            face_encodings
        ):

            top, right, bottom, left = face_location

            original_location = (
                int(top / scale),
                int(right / scale),
                int(bottom / scale),
                int(left / scale)
            )

            try:

                student_id, distance, recognized = (
                    self.find_best_match(face_encoding)
                )

                results.append({
                    "student_id": student_id,
                    "face_location": original_location,
                    "distance": (
                        round(distance, 4)
                        if distance is not None
                        else None
                    ),
                    "recognized": recognized
                })

                print(
                    "Face distance:",
                    round(distance, 4)
                    if distance is not None
                    else None,
                    "| Recognized:",
                    recognized,
                    "| Student:",
                    student_id
                )

            except Exception as e:

                print("Error processing face:", e)

                results.append({
                    "student_id": None,
                    "face_location": original_location,
                    "distance": None,
                    "recognized": False
                })

        return results