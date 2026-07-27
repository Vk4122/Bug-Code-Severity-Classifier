<img width="1917" height="927" alt="Bug severity Classifier 1" src="https://github.com/user-attachments/assets/a3e0dec4-fe17-492d-94af-daf1d83a1058" />
<img width="1912" height="842" alt="Bug  Severity Classifier 2" src="https://github.com/user-attachments/assets/2b7a358e-4b06-4cbf-adb2-b97129e46192" />
<img width="1911" height="919" alt="Chart" src="https://github.com/user-attachments/assets/3523804c-75dc-4f2b-adf1-7d2fdea25ab8" />


<img width="1917" height="892" alt="Prediction" src="https://github.com/user-attachments/assets/f17072d3-1485-472b-a5fb-270cbd576a32" />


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
