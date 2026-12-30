AI Smart Attendance Monitoring System

An AI-powered attendance monitoring system that automates student attendance using real-time face recognition. Built with Python, Flask, OpenCV and MySQL.

Project Overview

The AI Smart Attendance Monitoring System is designed to simplify and automate the traditional attendance process.

The system uses facial recognition technology to identify registered students through a webcam and record their attendance automatically.

It provides an admin dashboard for managing students, monitoring attendance and generating reports.

Features

* Admin Authentication: Secure login and logout functionality.
* Student Management: Add, view, update and delete student records.
* Face Dataset Collection: Capture and store face images for registered students.
* Face Recognition: Identify students using real-time webcam input.
* Automatic Attendance: Record attendance when a registered student is recognized.
* Attendance Management: View and manage attendance records.
* Attendance Reports: Generate attendance reports.
* Excel Export: Export attendance reports into Excel format.
* Dashboard: Monitor student and attendance information.

Technologies Used

Category	Technologies
Programming Language	Python
Backend	Flask
Frontend	HTML, CSS, JavaScript, Bootstrap
Database	MySQL
Computer Vision	OpenCV
Face Recognition	face-recognition, dlib
ORM	Flask-SQLAlchemy
Data Export	Excel

Project Structure

AI-Smart-Attendance-System/
│
├── app/
│   ├── attendance/
│   ├── auth/
│   ├── face/
│   ├── models/
│   ├── reports/
│   ├── routes/
│   ├── students/
│   ├── static/
│   └── templates/
│
├── datasets/
├── encodings/
├── instance/
│
├── create_admin.py
├── requirements.txt
├── run.py
├── .env.example
├── .gitignore
└── README.md

Installation and Setup

1. Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Smart-Attendance-System

2. Create a Virtual Environment

python3 -m venv .venv

Activate it:

macOS/Linux:

source .venv/bin/activate

Windows:

.venv\Scripts\activate

3. Install Dependencies

pip install -r requirements.txt

4. Configure MySQL Database

Install and start MySQL.

Create a database:

CREATE DATABASE ai_smart_attendance;

Configure your database connection and application settings using environment variables.

Create a .env file in the project root.

Add your own database credentials and secret key. Never upload this file to GitHub.

5. Initialize the Database

Run the application-specific database initialization process.

Create an administrator account using:

python create_admin.py

6. Run the Application

python run.py

Open your browser:

http://127.0.0.1:5000/

Face Recognition Workflow

1. Register a student through the admin dashboard.
2. Capture the student’s face images using the webcam.
3. Generate face encodings from the collected images.
4. Start real-time face recognition.
5. Identify registered students.
6. Automatically record attendance.

Security and Privacy

* Student face datasets and biometric encodings are excluded from the repository.
* Database credentials and secret keys should be stored in environment variables.
* Access to administrative functionality requires authentication.

Future Scope

* Enhanced recognition accuracy.
* Improved attendance analytics.
* Additional reporting features.
* Notification integration.
* Advanced anti-spoofing capabilities.

Author

Aayush Kumar

B.Tech – Computer Science and Engineering (AI & ML)

IMS Engineering College, Ghaziabad

⸻

Developed as an academic AI/ML project.
