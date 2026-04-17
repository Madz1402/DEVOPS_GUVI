#  Internship Mentoring System (Dockerized Full Stack Project)

##  Overview

This project is a full-stack web application that allows users to:

- Login into the system
- Submit internship application forms

The application is fully containerized using Docker and deployed on AWS EC2.

---

## Tech Stack

- Frontend: HTML, Bootstrap, JavaScript
- Backend: Flask (Python)
- Database: PostgreSQL
- Containerization: Docker, Docker Compose
- Cloud: AWS EC2
- CI/CD: Jenkins

---

## Project Structure

Internship_Mentoring/
│
├── frontend/
│   ├── login2.html
│   ├── form.html
│   ├── home.html
│   ├── images/
│
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   ├── Dockerfile
│
├── docker-compose.yml
├── init.sql
├── Jenkinsfile
└── README.md

---

##  Features

- User Login Page
- Internship Application Form
- Backend API Integration
- Data stored in PostgreSQL database
- Fully containerized using Docker
- Deployed on AWS EC2
- CI/CD automation using Jenkins

---

##  How to Run the Project

### 1. Connect to EC2

```bash
ssh -i your-key.pem ubuntu@<EC2-IP>