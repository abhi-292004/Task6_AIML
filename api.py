from fastapi import FastAPI
import pandas as pd
import joblib

app = FastAPI(
    title="Task06 AI/ML Recommendation API",
    version="1.0"
)

students = pd.read_csv("data/students.csv")
jobs = pd.read_csv("data/jobs.csv")

similarity = joblib.load("models/baseline_model.pkl")


@app.get("/")
def home():
    return {
        "message": "Task06 Recommendation API Running Successfully"
    }


@app.get("/students")
def get_students():
    return students.to_dict(orient="records")


@app.get("/jobs")
def get_jobs():
    return jobs.to_dict(orient="records")


@app.get("/recommend/{student_id}")
def recommend(student_id: int):

    student = students[
        students["student_id"] == student_id
    ]

    if student.empty:
        return {
            "error": "Student not found"
        }

    index = student.index[0]

    best_job_index = similarity[index].argmax()

    job = jobs.iloc[best_job_index]

    score = round(
        similarity[index][best_job_index] * 100,
        2
    )

    student_skills = set(
        student.iloc[0]["skills"].lower().split(",")
    )

    job_skills = set(
        job["required_skills"].lower().split(",")
    )

    matched = list(student_skills.intersection(job_skills))

    missing = list(job_skills.difference(student_skills))

    return {

        "student_id": student_id,

        "student_name": student.iloc[0]["name"],

        "recommended_job": job["job_title"],

        "match_score": score,

        "matched_skills": matched,

        "missing_skills": missing,

        "reason": f"{len(matched)} required skills matched."

    }