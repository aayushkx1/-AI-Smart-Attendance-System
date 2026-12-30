"""
=========================================================
AI Smart Attendance Monitoring System

File: app/face/camera.py

Description:
Live webcam streaming with face detection.

Author: Aayush Kumar
=========================================================
"""

import cv2


class VideoCamera:
    """
    Handles webcam operations.
    """

    def __init__(self):

        self.camera = cv2.VideoCapture(0)

        # ---------------------------------------------
        # Load Haar Cascade Face Detector
        # ---------------------------------------------

        self.face_detector = cv2.CascadeClassifier(

            cv2.data.haarcascades +
            "haarcascade_frontalface_default.xml"

        )

    def __del__(self):

        if self.camera.isOpened():
            self.camera.release()

    def get_frame(self):
        """
        Capture a frame and detect faces.
        """

        success, frame = self.camera.read()

        if not success:
            return None

        # ---------------------------------------------
        # Convert to Grayscale
        # ---------------------------------------------

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        # ---------------------------------------------
        # Detect Faces
        # ---------------------------------------------

        faces = self.face_detector.detectMultiScale(

            gray,

            scaleFactor=1.2,

            minNeighbors=5,

            minSize=(80, 80)

        )

        # ---------------------------------------------
        # Draw Face Rectangle
        # ---------------------------------------------

        for (x, y, w, h) in faces:

            cv2.rectangle(

                frame,

                (x, y),

                (x + w, y + h),

                (0, 255, 0),

                2

            )

        # ---------------------------------------------
        # Encode Frame
        # ---------------------------------------------

        _, buffer = cv2.imencode(

            ".jpg",

            frame

        )

        return buffer.tobytes()