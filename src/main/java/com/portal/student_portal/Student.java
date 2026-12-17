 package com.portal.student_portal;

import jakarta.persistence.*;

@Entity
public class Student {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    private String name;
    private String email;
    private String gender;
    private int studyHours;
    private int attendanceRate;
    private int previousGrade;
    private String predictedPerformance;
    private String recommendation;

    // Empty Constructor (Required by Spring)
    public Student() {}

    // Getters and Setters
    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }
    public String getName() { return name; }
    public void setName(String name) { this.name = name; }
    public String getEmail() { return email; }
    public void setEmail(String email) { this.email = email; }
    public String getGender() { return gender; }
    public void setGender(String gender) { this.gender = gender; }
    public int getStudyHours() { return studyHours; }
    public void setStudyHours(int studyHours) { this.studyHours = studyHours; }
    public int getAttendanceRate() { return attendanceRate; }
    public void setAttendanceRate(int attendanceRate) { this.attendanceRate = attendanceRate; }
    public int getPreviousGrade() { return previousGrade; }
    public void setPreviousGrade(int previousGrade) { this.previousGrade = previousGrade; }
    public String getPredictedPerformance() { return predictedPerformance; }
    public void setPredictedPerformance(String predictedPerformance) { this.predictedPerformance = predictedPerformance; }
    public String getRecommendation() { return recommendation; }
    public void setRecommendation(String recommendation) { this.recommendation = recommendation; }
}