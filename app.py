from src.preprocessing import preprocess
from src.feature_engineering import create_vectors
from src.baseline_matching import BaselineMatcher
from src.recommendation import save_recommendations
from src.save_model import (
    save_similarity,
    save_vectorizer,
)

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

df = save_recommendations(
    recommendations
)

save_similarity(
    matcher.get_similarity_matrix()
)

save_vectorizer(
    vectorizer
)

print(df)

print("\nProject Completed Successfully")