from src.preprocessing import preprocess
from src.feature_engineering import create_vectors
from src.baseline_matching import BaselineMatcher


students, jobs = preprocess(
    "data/students.csv",
    "data/jobs.csv"
)

vectorizer, student_vectors, job_vectors = create_vectors(
    students,
    jobs
)

matcher = BaselineMatcher(
    student_vectors,
    job_vectors
)

recommendations = matcher.recommend_jobs(
    students,
    jobs
)

print(recommendations)