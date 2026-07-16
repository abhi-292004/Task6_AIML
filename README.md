# Task06_AIML

## AI/ML Engineer - Week 3 Phase 2

This project implements a baseline AI-powered Job Recommendation System for PlaceMux. The system recommends the most suitable job for students based on their verified skills using a similarity-based matching algorithm.

---

## Features

- Student Skill Matching
- Job Recommendation
- Match Score
- Explainable AI Recommendation
- Cosine Similarity
- FastAPI REST API
- Accuracy Evaluation
- Precision
- Recall
- False Positive Rate
- Model Persistence using Joblib

---

## Project Structure

Task06_AIML/

├── api.py

├── requirements.txt

├── README.md

├── data/

│ ├── students.csv

│ └── jobs.csv

├── models/

│ ├── baseline_model.pkl

│ └── vectorizer.pkl

├── outputs/

│ ├── recommendation_results.csv

│ └── metrics_report.txt

├── notebooks/

│ └── Task06_Baseline_Matching.ipynb

└── screenshots/

---

## Technologies

- Python
- Pandas
- NumPy
- Scikit-learn
- FastAPI
- Joblib
- Jupyter Notebook

---

## Algorithm

1. Load Student Dataset

2. Load Job Dataset

3. Convert Skills into Vectors

4. Compute Cosine Similarity

5. Recommend Best Job

6. Generate Match Score

7. Evaluate Model

---

## API Endpoints

### Home

GET /

### Students

GET /students

### Jobs

GET /jobs

### Recommendation

GET /recommend/{student_id}

---

## Evaluation Metrics

- Accuracy
- Precision
- Recall
- False Positive Rate

---

## Run Project

Create Virtual Environment

python -m venv venv

Activate

Windows

venv\Scripts\activate

Install Requirements

pip install -r requirements.txt

Run API

uvicorn api:app --reload

Open Browser

http://127.0.0.1:8000/docs

---

## Output

Student Recommendation

Match Score

Matched Skills

Missing Skills

Evaluation Report

---

## Author

Abhishek Kakarwal
