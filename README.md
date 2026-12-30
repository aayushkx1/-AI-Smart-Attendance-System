🎓 AI Smart Attendance Monitoring System

An AI-powered attendance monitoring system that automates student attendance using real-time face recognition.

Built using Python, Flask, OpenCV, Face Recognition and MySQL.

🚀 Project Overview

The AI Smart Attendance Monitoring System is designed to simplify and automate the traditional attendance management process.

The system uses facial recognition technology to identify registered students through a webcam and automatically record their attendance.

It provides an admin dashboard to manage students, collect face datasets, monitor attendance records and generate downloadable attendance reports.

✨ Features

1. Admin Authentication

* Secure admin login and logout.
* Password hashing.
* Protected administrative pages.

2. Student Management

* Add new students.
* View student details.
* Update student information.
* Delete student records.

3. Face Dataset Collection

* Capture student face images using a webcam.
* Store face datasets for registered students.
* Organize collected face data.

4. Face Recognition

* Real-time face detection.
* Face encoding generation.
* Recognition of registered students.
* Webcam-based recognition system.

5. Automatic Attendance

* Automatically identify registered students.
* Record attendance after successful recognition.
* Maintain attendance records in MySQL.

6. Attendance Management

* View attendance records.
* Monitor student attendance.
* Manage attendance information.

7. Attendance Reports

* Generate attendance reports.
* View attendance information.
* Export reports into Excel format.

8. Admin Dashboard

* Student statistics.
* Attendance overview.
* Centralized management interface.

🛠️ Technology Stack

Category	Technologies
Programming Language	Python
Backend	Flask
Frontend	HTML, CSS, JavaScript, Bootstrap
Database	MySQL
Computer Vision	OpenCV
Face Recognition	Face Recognition, dlib
ORM	Flask-SQLAlchemy
Authentication	Flask-Login
Forms	Flask-WTF
Data Export	Excel

📂 Project Structure

AI-Smart-Attendance-System/
│
├── app/
│   │
│   ├── attendance/
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   └── service.py
│   │
│   ├── auth/
│   │   ├── __init__.py
│   │   ├── forms.py
│   │   └── routes.py
│   │
│   ├── face/
│   │   ├── __init__.py
│   │   ├── camera.py
│   │   ├── dataset.py
│   │   ├── detector.py
│   │   ├── encoder.py
│   │   ├── recognizer.py
│   │   ├── routes.py
│   │   └── stream.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── attendance.py
│   │   └── student.py
│   │
│   ├── reports/
│   │   ├── __init__.py
│   │   └── routes.py
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   └── main.py
│   │
│   ├── students/
│   │   ├── __init__.py
│   │   ├── forms.py
│   │   └── routes.py
│   │
│   ├── static/
│   │   ├── css/
│   │   ├── js/
│   │   └── uploads/
│   │
│   ├── templates/
│   │
│   ├── config.py
│   └── __init__.py
│
├── create_admin.py
├── requirements.txt
├── run.py
├── .gitignore
└── README.md

⚙️ Installation and Setup

Prerequisites

* Python 3
* MySQL Server
* Git
* Webcam
* Code editor (VS Code recommended)

1. Clone the Repository

git clone https://github.com/aayushkx1/-AI-Smart-Attendance-System.git

Navigate into the downloaded project:

cd -- -AI-Smart-Attendance-System

2. Create a Virtual Environment

python3 -m venv .venv

Activate the environment.

macOS / Linux:

source .venv/bin/activate

Windows:

.venv\Scripts\activate

3. Install Dependencies

pip install -r requirements.txt

4. Configure MySQL Database

Start your MySQL server.

Create a database:

CREATE DATABASE ai_smart_attendance;

Create a .env file in the project root directory.

Add your database configuration:

SECRET_KEY=your_secret_key
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=ai_smart_attendance

Replace the example values with your own configuration.

Important: Never upload your .env file or database credentials to GitHub.

5. Initialize the Database

The Flask application initializes the required database tables when the application is created.

Run:

python create_admin.py

Follow the terminal instructions to create your administrator account.

6. Run the Application

python run.py

Open your browser:

http://127.0.0.1:5000/

Log in using your administrator credentials.

🔄 Face Recognition Workflow

The system follows this workflow:

1. Admin registers a new student.
2. Student face images are captured using a webcam.
3. Face encoding is generated from the collected dataset.
4. The recognition system loads the registered face encodings.
5. The webcam identifies registered students in real time.
6. Attendance is automatically recorded for recognized students.
7. Attendance records can be viewed and exported through the reports section.

🔐 Security and Privacy

* Admin passwords are stored using password hashing.
* Administrative pages require authentication.
* Database credentials are managed through environment variables.
* Student face datasets and generated encodings are excluded from GitHub.
* Private database files are excluded from the repository.

🔮 Future Improvements

* Advanced attendance analytics.
* Improved face recognition accuracy.
* Email notifications.
* Advanced anti-spoofing functionality.
* Attendance visualization and graphical reports.

👨‍💻 Author

Aayush Kumar

B.Tech – Computer Science and Engineering (AI & ML)

IMS Engineering College, Ghaziabad

GitHub: @aayushkx1

⸻

⭐ If you find this project interesting, consider giving the repository a star!

Developed as an academic AI/ML project.