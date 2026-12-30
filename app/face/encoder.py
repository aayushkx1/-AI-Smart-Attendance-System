"""
=========================================================
AI Smart Attendance Monitoring System

File: app/face/encoder.py

Description:
Generate and save face encodings for all students.

Author: Aayush Kumar
=========================================================
"""

import os
import pickle

import face_recognition


# =========================================================
# Project Paths
# =========================================================

BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../..")
)

DATASET_DIR = os.path.join(BASE_DIR, "datasets")

ENCODING_DIR = os.path.join(BASE_DIR, "encodings")

ENCODING_FILE = os.path.join(
    ENCODING_DIR,
    "encodings.pkl"
)


# =========================================================
# Generate Face Encodings
# =========================================================

def generate_encodings():

    known_encodings = []
    known_student_ids = []

    # Create encoding directory if it does not exist.
    os.makedirs(ENCODING_DIR, exist_ok=True)

    # Check dataset directory.
    if not os.path.exists(DATASET_DIR):

        print("Dataset directory not found.")

        return known_encodings, known_student_ids

    print("\nStarting face encoding generation...")

    # Get all student folders.
    student_folders = sorted(os.listdir(DATASET_DIR))

    total_images = 0
    successful_images = 0
    skipped_images = 0

    for student_id in student_folders:

        student_path = os.path.join(
            DATASET_DIR,
            student_id
        )

        # Ignore files.
        if not os.path.isdir(student_path):
            continue

        print(f"\nProcessing student: {student_id}")

        image_files = sorted(os.listdir(student_path))

        for image_name in image_files:

            # Accept supported image formats.
            if not image_name.lower().endswith(
                (".jpg", ".jpeg", ".png")
            ):
                continue

            image_path = os.path.join(
                student_path,
                image_name
            )

            total_images += 1

            try:

                # Load image.
                image = face_recognition.load_image_file(
                    image_path
                )

                # Detect faces.
                face_locations = face_recognition.face_locations(
                    image,
                    model="hog"
                )

                # Exactly one face is required.
                if len(face_locations) != 1:

                    skipped_images += 1

                    print(
                        f"Skipped {image_name}: "
                        f"Expected 1 face, found {len(face_locations)}"
                    )

                    continue

                # Generate encoding.
                face_encodings = face_recognition.face_encodings(
                    image,
                    known_face_locations=face_locations
                )

                if not face_encodings:

                    skipped_images += 1

                    print(
                        f"Skipped {image_name}: Encoding failed."
                    )

                    continue

                # Store encoding and student ID.
                known_encodings.append(face_encodings[0])

                known_student_ids.append(student_id)

                successful_images += 1

            except Exception as error:

                skipped_images += 1

                print(
                    f"Error processing {image_name}: {error}"
                )

    # =====================================================
    # Save Encodings Safely
    # =====================================================

    if not known_encodings:

        print("\nNo valid face encodings generated.")

        return known_encodings, known_student_ids

    temporary_file = ENCODING_FILE + ".tmp"

    try:

        with open(temporary_file, "wb") as file:

            pickle.dump(
                {
                    "encodings": known_encodings,
                    "student_ids": known_student_ids
                },
                file
            )

        # Replace old file only after successful saving.
        os.replace(
            temporary_file,
            ENCODING_FILE
        )

    except Exception:

        if os.path.exists(temporary_file):
            os.remove(temporary_file)

        raise

    # =====================================================
    # Summary
    # =====================================================

    print("\n======================================")
    print("FACE ENCODING GENERATION COMPLETED")
    print("======================================")

    print(f"Total images: {total_images}")

    print(f"Successfully encoded: {successful_images}")

    print(f"Skipped images: {skipped_images}")

    print(f"Total encodings: {len(known_encodings)}")

    print(f"Saved file: {ENCODING_FILE}")

    print("======================================\n")

    return known_encodings, known_student_ids


# =========================================================
# Run Directly
# =========================================================

if __name__ == "__main__":

    generate_encodings()