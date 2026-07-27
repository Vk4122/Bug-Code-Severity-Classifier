


https://github.com/user-attachments/assets/8e0e8b54-a35e-4b9f-852c-8f4259d4bad1





# 🐞 Bug Severity Classifier

## 📌 Project Overview

The Bug Severity Classifier is a Machine Learning application that predicts the severity of software bugs using GitHub issue reports.

The model classifies bugs into:

- 🔴 High
- 🟡 Medium
- 🟢 Low

The application provides:

- Single Bug Prediction
- Batch CSV Prediction
- Interactive Dashboard
- Data Visualization
- CSV Download

---

## 🚀 Features

- Predict bug severity from text
- Batch prediction using CSV files
- Interactive Streamlit dashboard
- REST API using FastAPI
- Pie Chart visualization
- Bar Chart visualization
- Download prediction results

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- TF-IDF
- Logistic Regression
- FastAPI
- Streamlit
- Matplotlib
- Joblib

---

## 📂 Project Structure

```
Bug-Code-Severity-Classifier/
│
├── app.py
├── dashboard.py
├── batch_scorer.py
├── Model_Training.ipynb
├── final_dataset.csv
├── severity_model.pkl
├── tfidf_vectorizer.pkl
├── requirements.txt
├── README.md
└── screenshots/
```

---

## ▶️ How to Run

### Install dependencies

```bash
pip install -r requirements.txt
```

### Start FastAPI

```bash
uvicorn app:app --reload
```

### Start Streamlit Dashboard

```bash
streamlit run dashboard.py
```

---

## 📊 Machine Learning Pipeline

1. Data Collection from GitHub Issues
2. Data Cleaning
3. TF-IDF Feature Extraction
4. Logistic Regression Model Training
5. Model Evaluation
6. Save Model using Joblib
7. FastAPI Deployment
8. Streamlit Dashboard

---

## 📈 Model Performance

- Model: Logistic Regression
- Feature Extraction: TF-IDF
- Accuracy: **75.5%**

---

## 👨‍💻 Developed By

**Vinay Kulkarni**

B.Tech Computer Engineering
