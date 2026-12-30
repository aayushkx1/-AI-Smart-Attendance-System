# 🎓 AI Smart Attendance Monitoring System

An AI-powered Face Recognition Based Attendance Management System built using Python and Flask. The application automates student attendance using real-time face recognition through a webcam, reducing manual work and improving attendance management.

The system provides an interactive admin dashboard, student management, automatic attendance marking, and attendance report generation with a simple and user-friendly interface.

⸻

## 🚀 Features

* 🔐 Admin Authentication – Secure admin login and logout.
* 📊 Admin Dashboard – Overview of students and attendance records.
* 👨‍🎓 Student Management – Add, update, view, and manage student details.
* 📸 Face Dataset Collection – Capture and store student face images.
* 🧠 AI Face Recognition – Recognize registered students using facial features.
* 📷 Live Webcam Detection – Real-time face detection through webcam.
* ✅ Automatic Attendance – Automatically mark attendance when a registered student is recognized.
* 📅 Attendance Management – View and manage attendance records.
* 📈 Attendance Reports – Generate and view attendance reports.
* 📑 Excel Export – Download attendance reports in Excel format.
* 🎨 Responsive Interface – Clean and user-friendly web interface.

⸻

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Computer Vision | OpenCV |
| Face Recognition | Face Recognition Library |
| Database | MySQL |
| ORM | SQLAlchemy |
| Authentication | Flask-Login |
| Frontend | HTML, CSS, JavaScript |
| UI Framework | Bootstrap |
| Data Processing | NumPy, Pandas |
| Report Generation | OpenPyXL |
| Version Control | Git & GitHub |

⸻

## 📸 Application Screenshots

### 1. Admin Dashboard

![Admin Dashboard](screenshots/dashboard.png)

### 2. Student Management

![Student Management](screenshots/student-management.png)

### 3. Attendance Management

![Attendance Management](screenshots/attendance.png)

### 4. Face Recognition

![Face Recognition](screenshots/face-recognition.png)

### 5. Attendance Reports

![Attendance Reports](screenshots/attendance-reports.png)

⸻

## 📂 Project Structure

```text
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
│   │   ├── css/
│   │   └── js/
│   ├── templates/
│   ├── config.py
│   └── __init__.py
│
├── create_admin.py
├── requirements.txt
├── run.py
├── .gitignore
└── README.md
```

⸻

## ⚙️ Installation & Setup

### 1. Clone the Repository

git clone https://github.com/aayushkk1/AI-Smart-Attendance-System.git

### 2. Navigate to Project Directory

cd AI-Smart-Attendance-System

### 3. Create Virtual Environment

python3 -m venv .venv

### 4. Activate Virtual Environment

For macOS / Linux:

source .venv/bin/activate

For Windows:

.venv\Scripts\activate

### 5. Install Dependencies

pip install -r requirements.txt

### 6. Configure Database

* Install and start MySQL.
* Create the required database.
* Configure database credentials in the application configuration.
* Initialize the database tables.

### 7. Run the Application

python run.py

Open your browser and visit:

http://127.0.0.1:5000

⸻

## 🔄 How It Works

1. Admin logs into the system.
2. Admin registers students and enters their details.
3. Student face images are captured using the webcam.
4. The system generates and stores facial encodings.
5. During attendance, the webcam detects and recognizes registered students.
6. Attendance is automatically recorded in the MySQL database.
7. Admin can view attendance records and export reports to Excel.

⸻

## 🎯 Project Objectives

* Automate the traditional attendance process.
* Reduce manual attendance recording.
* Implement AI-based face recognition for student identification.
* Maintain centralized student and attendance records.
* Generate organized attendance reports.
* Provide an easy-to-use attendance management platform.

⸻

## 👨‍💻 Developed By

Aayush Kumar

B.Tech – Computer Science & Engineering (AI & ML)

IMS Engineering College, Ghaziabad

⸻

⭐ If you find this project useful, consider giving it a star!