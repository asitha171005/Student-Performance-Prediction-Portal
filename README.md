# Student Performance Prediction Portal

A Flask web application that uses a Random Forest classifier to predict a student's academic performance category from study time, attendance, and previous grades.

## Features

- Student input form for study hours, attendance percentage, and previous grade.
- Random Forest classification into **Low**, **Medium**, or **High** performance.
- Recommendation text based on the predicted category.
- Prediction history displayed in the current browser session.
- Model and label encoder are saved locally with Joblib after training.

## Technology stack

- Python
- Flask
- Pandas and NumPy
- Scikit-learn (Random Forest Classifier, LabelEncoder)
- Joblib
- HTML, CSS and JavaScript

## Project structure

```text
Student-Performance-Prediction-Portal/
├── app.py
├── Math-Students.csv
├── requirements.txt
├── README.md
├── .gitignore
└── templates/
    └── index.html
```

`Math-Students.csv` is the dataset used by the training script. Add your existing dataset file to the project root; it is not included in this source-code bundle.

## Setup and run

1. Install Python 3.9 or later.
2. Download or clone this repository.
3. Place `Math-Students.csv` in the same folder as `app.py`.
4. Open a terminal in the project folder.
5. Create and activate a virtual environment (recommended):

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

6. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

7. Start the application:

   ```bash
   python app.py
   ```

8. Open http://127.0.0.1:5000 in your browser.

The first start trains the model from `Math-Students.csv` and saves `student_performance_model.joblib` and `label_encoder.joblib` in the project folder.

## Prediction inputs and dataset mapping

The dataset training features are `studytime`, `absences`, `G1`, and `G2`; the target is derived from `G3`:

- `G3 < 10` → Low
- `10 <= G3 < 15` → Medium
- `G3 >= 15` → High

The web form accepts study hours, attendance percentage, and a previous grade on a 0–100 scale. The backend maps these values to the feature scales used by the dataset before prediction. This mapping is a simplifying assumption and should be validated before using the predictions for real academic decisions.

## Important limitations

- This is an educational prediction project, not a validated assessment tool. Predictions are estimates and should not be used as the sole basis for academic decisions.
- The current history table is held in browser memory only; there is no database persistence or student account system in this Flask version.
- The model is trained from the supplied CSV. Its quality depends on dataset suitability and should be evaluated with appropriate metrics before making performance claims.
- The project does not claim a particular accuracy score.

## API

`POST /predict`

Example JSON body:

```json
{
  "study_hours": 3,
  "attendance": 85,
  "previous_grade": 72
}
```

Example response:

```json
{
  "prediction": "Medium",
  "recommendation": "Review previous assessments and practise regularly to improve."
}
```
