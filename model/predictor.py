import joblib
import numpy as np

model = joblib.load("model/hypertension_model.pkl")

def predict_hypertension(age, gender, bmi, systolic_bp, diastolic_bp, cholesterol, smoking, physical_activity):

    input_data = np.array([[age, gender, bmi, systolic_bp, diastolic_bp, cholesterol, smoking, physical_activity]])

    prediction = model.predict(input_data)[0]

    probability = model.predict_proba(input_data)[0][1]

    probability = round(probability * 100, 2)

    if prediction == 1:
        risk = "High Risk"
    else:
        risk = "Low Risk"

    return risk, probability
