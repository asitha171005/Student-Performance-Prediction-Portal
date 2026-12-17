
from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, request
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score

BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "Math-Students.csv"
MODEL_PATH = BASE_DIR / "student_performance_model.joblib"
ENCODER_PATH = BASE_DIR / "label_encoder.joblib"

FEATURES = ["studytime", "absences", "G1", "G2"]

app = Flask(__name__)

model = None
label_encoder = None
model_accuracy = None


def categorize_performance(grade):
    if grade < 10:
        return "Low"
    if grade < 15:
        return "Medium"
    return "High"


def train_model():
    global model, label_encoder, model_accuracy

    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            "Math-Students.csv not found in project folder."
        )

    df = pd.read_csv(DATASET_PATH)

    missing = [c for c in FEATURES + ["G3"] if c not in df.columns]
    if missing:
        raise ValueError(f"Missing dataset columns: {missing}")

    df = df[FEATURES + ["G3"]].dropna()
    df["performance_level"] = df["G3"].apply(
        categorize_performance
    )

    X = df[FEATURES]
    y = df["performance_level"]

    label_encoder = LabelEncoder()
    y_encoded = label_encoder.fit_transform(y)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y_encoded,
        test_size=0.2,
        random_state=42,
        stratify=y_encoded
    )

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    model_accuracy = round(
        accuracy_score(y_test, predictions) * 100, 2
    )

    joblib.dump(model, MODEL_PATH)
    joblib.dump(label_encoder, ENCODER_PATH)

    print(f"Model Test Accuracy: {model_accuracy}%")


def ensure_model():
    global model, label_encoder

    if model is None or label_encoder is None:
        train_model()


@app.route("/", methods=["GET"])
def home():
    return jsonify(
        message="Student Performance Prediction API is running!",
        endpoints=["/accuracy", "/predict"]
    )


@app.route("/accuracy", methods=["GET"])
def accuracy():
    try:
        ensure_model()
        return jsonify(accuracy=model_accuracy)
    except Exception as error:
        return jsonify(error=str(error)), 500


@app.route("/predict", methods=["POST"])
def predict():
    try:
        ensure_model()

        data = request.get_json(silent=True) or {}

        study_hours = int(data.get("study_hours", 2))
        attendance = int(data.get("attendance", 80))
        previous_grade = float(data.get("previous_grade", 50))

        if not 0 <= study_hours <= 24:
            return jsonify(
                error="Study hours must be between 0 and 24."
            ), 400

        if not 0 <= attendance <= 100:
            return jsonify(
                error="Attendance must be between 0 and 100."
            ), 400

        if not 0 <= previous_grade <= 100:
            return jsonify(
                error="Previous grade must be between 0 and 100."
            ), 400

        studytime = min(
            4, max(1, (study_hours // 3) or 1)
        )

        absences = 100 - attendance
        g1 = previous_grade / 5.0
        g2 = previous_grade / 5.0

        input_frame = pd.DataFrame(
            [[studytime, absences, g1, g2]],
            columns=FEATURES
        )

        encoded_prediction = model.predict(input_frame)

        prediction = label_encoder.inverse_transform(
            encoded_prediction
        )[0]

        recommendations = {
            "Low": (
                "Create a consistent study schedule and seek "
                "help with difficult topics."
            ),
            "Medium": (
                "Review previous assessments and practise "
                "regularly to improve."
            ),
            "High": (
                "Excellent predicted performance. "
                "Maintain your study habits."
            )
        }

        return jsonify(
            prediction=prediction,
            recommendation=recommendations[prediction],
            model_accuracy=model_accuracy
        )

    except (ValueError, TypeError) as error:
        return jsonify(error=f"Invalid input: {error}"), 400

    except Exception as error:
        return jsonify(
            error=f"Prediction failed: {error}"
        ), 500


if __name__ == "__main__":
    ensure_model()

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True,
        use_reloader=False
    )
