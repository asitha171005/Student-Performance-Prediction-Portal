# Student Performance Prediction Portal

A web-based Student Performance Prediction Portal combining Java Spring Boot, Python Machine Learning, and HTML.

## Technologies Used

- **Java Spring Boot:** Main backend application.
- **Python Flask:** Machine learning prediction service.
- **HTML, CSS, JavaScript:** Frontend interface.
- **Scikit-learn:** Machine learning model.
- **Pandas and NumPy:** Dataset processing.
- **Maven:** Java project dependency management.

## Project Structure

```text
Student-Performance-Prediction-Portal/
│
├── src/
│   └── main/
│       ├── java/
│       │   └── com/portal/student_portal/
│       │       ├── Student.java
│       │       ├── StudentController.java
│       │       ├── StudentService.java
│       │       ├── StudentRepository.java
│       │       └── StudentPortalApplication.java
│       │
│       └── resources/
│           ├── application.properties
│           └── templates/
│               └── index.html
│
├── pom.xml
│
├── python-ml/
│   ├── app.py
│   ├── requirements.txt
│   └── Math-Students.csv
│
└── README.md
```

## Project Description

This project aims to predict student academic performance using machine learning.

Java Spring Boot manages the main application backend, Python handles machine learning predictions, and HTML provides the user interface.

## Project Status

Java Spring Boot application and Python machine learning service are being integrated into one application.

