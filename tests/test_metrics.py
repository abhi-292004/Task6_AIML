from src.evaluation import ModelEvaluation

actual = [

    "Python Developer",

    "Backend Developer",

    "Data Scientist",

    "Frontend Developer"

]

predicted = [

    "Python Developer",

    "Backend Developer",

    "Data Scientist",

    "Frontend Developer"

]

evaluation = ModelEvaluation(
    actual,
    predicted
)

print("Accuracy :", evaluation.accuracy())

print("Precision :", evaluation.precision())

print("Recall :", evaluation.recall())

print("False Positive Rate :", evaluation.false_positive_rate())