from sklearn.metrics.pairwise import cosine_similarity


class BaselineMatcher:

    def __init__(self, student_vectors, job_vectors):

        self.student_vectors = student_vectors

        self.job_vectors = job_vectors

        self.similarity_matrix = cosine_similarity(
            student_vectors,
            job_vectors
        )

    def get_similarity_matrix(self):

        return self.similarity_matrix

    def recommend_jobs(self, students, jobs):

        recommendations = []

        for i in range(len(students)):

            scores = self.similarity_matrix[i]

            best_index = scores.argmax()

            recommendations.append({

                "student_id": students.iloc[i]["student_id"],

                "student_name": students.iloc[i]["name"],

                "recommended_job": jobs.iloc[best_index]["job_title"],

                "match_score": round(scores[best_index] * 100, 2)

            })

        return recommendations