import flask
from flask import Flask, request, jsonify
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import joblib
import os

app = Flask(__name__)
model = None

def train_model():
    global model
    print('Loading dataset...')
    try:
        # Using the correct filename and separator
        df = pd.read_csv('Math-Students.csv', sep=',')
        print('Dataset loaded successfully.')
    except Exception as e:
        print(f'Error loading file: {e}')
        return

    # Check if columns exist, if not, try to adapt or fail
    if 'G3' not in df.columns:
        print("Error: Dataset does not have 'G3' column. Please check the CSV file.")
        return

    def categorize_performance(grade):
        if grade < 10: return 'Low'
        elif grade < 15: return 'Medium'
        else: return 'High'

    df['performance_level'] = df['G3'].apply(categorize_performance)
    
    # Use only available columns
    X = df[['studytime', 'absences', 'G1', 'G2']]
    y = df['performance_level']
    
    le = LabelEncoder()
    y_encoded = le.fit_transform(y)
    print('Training model...')
    X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.2, random_state=42)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    print('Model Trained Successfully!')
    joblib.dump(le, 'label_encoder.joblib')

@app.route('/predict', methods=['POST'])
def predict():
    global model
    if not model: train_model()
    try:
        data = request.get_json()
        study_hours = int(data.get('study_hours', 2))
        attendance = int(data.get('attendance', 80))
        prev_grade = int(data.get('previous_grade', 50))
        model_studytime = min(4, max(1, study_hours // 3))
        model_absences = 100 - attendance
        model_g1 = prev_grade / 5.0
        model_g2 = prev_grade / 5.0
        input_features = [[model_studytime, model_absences, model_g1, model_g2]]
        prediction_encoded = model.predict(input_features)
        le = joblib.load('label_encoder.joblib')
        prediction_label = le.inverse_transform(prediction_encoded)[0]
        recommendation = ''
        if prediction_label == 'Low': recommendation = 'Focus on increasing study hours.'
        elif prediction_label == 'Medium': recommendation = 'Good potential. Review past exams.'
        else: recommendation = 'Excellent performance!'
        return jsonify({'prediction': prediction_label, 'recommendation': recommendation})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    train_model()
    app.run(port=5000, debug=True)
