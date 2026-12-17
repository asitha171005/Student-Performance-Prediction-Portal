package com.portal.student_portal;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpEntity;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestTemplate;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@Service
public class StudentService {

    @Autowired
    private StudentRepository repository;

    private final String AI_API_URL = "http://127.0.0.1:5000/predict";

    public Student saveStudent(Student student) {
        try {
            RestTemplate restTemplate = new RestTemplate();
            
            Map<String, Object> requestBody = new HashMap<>();
            requestBody.put("study_hours", student.getStudyHours());
            requestBody.put("attendance", student.getAttendanceRate());
            requestBody.put("previous_grade", student.getPreviousGrade());

            HttpHeaders headers = new HttpHeaders();
            headers.setContentType(MediaType.APPLICATION_JSON);
            HttpEntity<Map<String, Object>> request = new HttpEntity<>(requestBody, headers);

            @SuppressWarnings("unchecked")
            Map<String, String> response = restTemplate.postForObject(AI_API_URL, request, Map.class);
            
            if (response != null) {
                student.setPredictedPerformance(response.get("prediction"));
                student.setRecommendation(response.get("recommendation"));
            }
        } catch (Exception e) {
            student.setPredictedPerformance("Error");
            student.setRecommendation("AI Service unavailable. Is Python running?");
            e.printStackTrace();
        }
        return repository.save(student);
    }

    public List<Student> getAllStudents() {
        return repository.findAll();
    }
}