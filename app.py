from flask import Flask, request, jsonify, render_template
import joblib
import numpy as np

app = Flask(__name__)

# Load model and scaler
model = joblib.load('churn_model.pkl')
scaler = joblib.load('scaler.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()

        features = np.array([[
            float(data['SeniorCitizen']),
            float(data['tenure']),
            float(data['MonthlyCharges']),
            float(data['TotalCharges']),
            int(data['gender_Male']),
            int(data['Partner_Yes']),
            int(data['Dependents_Yes']),
            int(data['PhoneService_Yes']),
            int(data['PaperlessBilling_Yes']),
            int(data['MultipleLines_No phone service']),
            int(data['MultipleLines_Yes']),
            int(data['InternetService_Fiber optic']),
            int(data['InternetService_No']),
            int(data['OnlineSecurity_No internet service']),
            int(data['OnlineSecurity_Yes']),
            int(data['OnlineBackup_No internet service']),
            int(data['OnlineBackup_Yes']),
            int(data['DeviceProtection_No internet service']),
            int(data['DeviceProtection_Yes']),
            int(data['TechSupport_No internet service']),
            int(data['TechSupport_Yes']),
            int(data['StreamingTV_No internet service']),
            int(data['StreamingTV_Yes']),
            int(data['StreamingMovies_No internet service']),
            int(data['StreamingMovies_Yes']),
            int(data['Contract_One year']),
            int(data['Contract_Two year']),
            int(data['PaymentMethod_Credit card (automatic)']),
            int(data['PaymentMethod_Electronic check']),
            int(data['PaymentMethod_Mailed check']),
        ]])

        features_scaled = scaler.transform(features)
        prediction = model.predict(features_scaled)[0]
        probability = model.predict_proba(features_scaled)[0][1]
        probability_pct = round(float(probability) * 100, 2)
        if probability_pct >= 40:
            risk_level = 'high'
            message = '🔴 High Risk: This customer is very likely to churn!'
            advice = 'Immediate action needed — offer a discount or loyalty reward!'
        elif probability_pct >= 20:
            risk_level = 'medium'
            message = '⚠️ Medium Risk: This customer might churn!'
            advice = 'Consider reaching out with a better plan or support call.'
        else:
            risk_level = 'low'
            message = '✅ Low Risk: This customer is likely to stay!'
            advice = 'No immediate action needed — keep up the good service!'

        result = {
            'probability': probability_pct,
            'risk_level': risk_level,
            'message': message,
            'advice': advice
        }

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)