from evaluation import ModelEvaluation


def show_metrics(actual, predicted):

    evaluation = ModelEvaluation(
        actual,
        predicted
    )

    print("=" * 50)

    print("MODEL PERFORMANCE")

    print("=" * 50)

    print(
        "Accuracy :",
        round(
            evaluation.accuracy(),
            2
        )
    )

    print(
        "Precision :",
        round(
            evaluation.precision(),
            2
        )
    )

    print(
        "Recall :",
        round(
            evaluation.recall(),
            2
        )
    )

    print(
        "False Positive Rate :",
        round(
            evaluation.false_positive_rate(),
            2
        )
    )