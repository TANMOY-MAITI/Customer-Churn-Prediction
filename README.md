# 🔮 Customer Churn Prediction

A machine learning web application that predicts whether a telecom customer is likely to churn (cancel their subscription) based on their account details and usage patterns.

## 🌐 Live Demo
👉 [Click here to try the app](https://customer-churn-prediction-viz1.onrender.com/)

## 📌 Project Overview
Customer churn is one of the biggest challenges in the telecom industry. This project builds a complete end-to-end ML pipeline that:
- Analyzes customer behavior patterns
- Predicts churn probability for individual customers
- Classifies customers into Low / Medium / High risk bands
- Provides actionable business recommendations

## 🛠️ Tech Stack
| Layer | Technology |
|---|---|
| Language | Python 3 |
| ML Libraries | Scikit-learn, XGBoost, Imbalanced-learn |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| Version Control | Git + GitHub |
| Deployment | Render (Free Cloud) |

## 📊 Dataset
- **Source:** IBM Telco Customer Churn Dataset (Kaggle)
- **Size:** 7043 customers, 21 features
- **Churn Rate:** 26.5%

## 🤖 Models Trained
| Model | Accuracy | Recall (Churn) | AUC-ROC |
|---|---|---|---|
| Logistic Regression | 74% | 80% | 0.84 ✅ |
| Decision Tree | 72% | 55% | 0.67 ❌ |
| Random Forest | 78% | 60% | 0.82 |
| XGBoost | 76% | 59% | 0.81 |

**Best Model: Logistic Regression** — highest AUC-ROC (0.84) and best recall for churn detection.

## 🔑 Key Findings
- Month-to-month contract customers churn at ~42% rate
- Fiber optic internet customers churn more than DSL customers
- New customers (tenure < 10 months) are most likely to churn
- Higher monthly charges correlate strongly with churn

## 🚀 How to Run Locally
1. Clone the repository
```bash
git clone https://github.com/TANMOY-MAITI/Customer-Churn-Prediction.git
cd Customer-Churn-Prediction
```

2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Run the app
```bash
python app.py
```

5. Open browser and go to `http://127.0.0.1:5000`

## 📁 Project Structure
Customer_Churn_Prediction/
├── app.py                  → Flask backend
├── churn_model.pkl         → Trained ML model
├── scaler.pkl              → Feature scaler
├── requirements.txt        → Dependencies
├── Procfile                → Render deployment config
├── templates/
│   └── index.html          → Frontend webpage
└── static/
└── style.css           → Styling

## 👤 Author
**Tanmoy Maiti**
B.Tech — Computer Science & Engineering (AI & ML)
Brainware University, Kolkata

## 📄 License
This project is open source and available under the [MIT License](LICENSE).
