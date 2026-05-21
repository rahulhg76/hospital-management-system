# 🏥 Hospital Management System

A full-stack Hospital Management System developed using Python Django and MySQL.  
This project helps manage hospital operations such as patient registration, doctor management, appointment booking, prescriptions, chat communication, analytics dashboard, and video consultation.

---

# 🚀 Features

## 👨‍⚕ Doctor Module
- Doctor Registration & Login
- Doctor Dashboard
- View Patient Appointments
- Approve / Complete Appointments
- Add Prescriptions
- Chat with Patients
- Video Call Feature

---

## 🧑‍🤝‍🧑 Patient Module
- Patient Registration & Login
- Book Appointments
- View Appointment Status
- View Prescriptions
- Chat with Doctors
- Join Video Calls

---

## 📊 Dashboard & Analytics
- Appointment Statistics
- Pending / Approved / Completed Counts
- Interactive Dashboard UI

---

# 🛠 Technologies Used

- Python
- Django
- MySQL
- HTML
- CSS
- Bootstrap
- JavaScript
- WebRTC
- Django Channels

---

# 📂 Project Structure

```text
hospital_project/
│
├── hospital_project/
├── hospital_app/
├── templates/
├── static/
├── media/
├── manage.py
└── requirements.txt
```

---

# ⚙ Installation

## 1 Clone Repository

```bash
git clone https://github.com/rahulhg76/hospital-management-system.git
```

---

## 2 Open Project

```bash
cd hospital-management-system
```

---

## 3 Create Virtual Environment

```bash
python -m venv .venv
```

Activate:

### Windows
```bash
.venv\Scripts\activate
```

---

## 4 Install Requirements

```bash
pip install -r requirements.txt
```

---

## 5 Configure Database

Create MySQL database:

```sql
CREATE DATABASE hospital_db;
```

Update database credentials inside:

```text
settings.py
```

---

## 6 Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 7 Run Server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

---

# 📸 Modules Included

- Home Page
- Doctor Login/Register
- Patient Login/Register
- Appointment System
- Prescription System
- Chat System
- Video Call System
- Analytics Dashboard

---

# 🔒 Authentication

The system includes:
- Secure Login
- Role-based Access
- Session Authentication
- CSRF Protection

---

# 🌟 Future Enhancements

- Online Payment Integration
- AI-based Health Prediction
- Email Notifications
- Mobile Application
- Cloud Deployment
- Electronic Medical Records

---

# 👨‍💻 Developed By

Rahul H G

---

# 📄 License

This project is developed for educational and internship purposes.
