"""
=========================================================
AI Smart Attendance Monitoring System

File: app/face/stream.py

Description:
Video streaming generator.

Author: Aayush Kumar
=========================================================
"""

from app.face.camera import VideoCamera


camera = VideoCamera()


def generate_frames():
    """
    Generate webcam frames.
    """

    while True:

        frame = camera.get_frame()

        if frame is None:
            break

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n"
            + frame +
            b"\r\n"
        )