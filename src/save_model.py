import joblib


def save_similarity(similarity):

    joblib.dump(
        similarity,
        "models/baseline_model.pkl"
    )


def save_vectorizer(vectorizer):

    joblib.dump(
        vectorizer,
        "models/vectorizer.pkl"
    )