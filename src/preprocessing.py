import pandas as pd


def load_data(student_path, job_path):
    students = pd.read_csv(student_path)
    jobs = pd.read_csv(job_path)
    return students, jobs


def clean_skills(df, column):
    df[column] = (
        df[column]
        .str.lower()
        .str.replace(" ", "", regex=False)
    )
    return df


def preprocess(student_path, job_path):

    students, jobs = load_data(student_path, job_path)

    students = clean_skills(students, "skills")

    jobs = clean_skills(jobs, "required_skills")

    return students, jobs