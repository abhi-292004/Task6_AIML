from sklearn.feature_extraction.text import CountVectorizer


def create_vectors(students, jobs):

    corpus = students["skills"].tolist() + jobs["required_skills"].tolist()

    vectorizer = CountVectorizer()

    vectors = vectorizer.fit_transform(corpus)

    student_vectors = vectors[:len(students)]

    job_vectors = vectors[len(students):]

    return vectorizer, student_vectors, job_vectors
