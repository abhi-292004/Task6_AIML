class Explainability:

    @staticmethod
    def generate_reason(student_skills, job_skills):

        student_set = set(
            skill.strip().lower()
            for skill in student_skills.split(",")
        )

        job_set = set(
            skill.strip().lower()
            for skill in job_skills.split(",")
        )

        matched = list(student_set.intersection(job_set))

        missing = list(job_set.difference(student_set))

        return {

            "matched_skills": matched,

            "missing_skills": missing,

            "matched_count": len(matched),

            "reason":
            f"{len(matched)} required skills matched."

        }