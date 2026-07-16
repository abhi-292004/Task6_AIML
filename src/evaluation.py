from sklearn.metrics import accuracy_score
from sklearn.metrics import precision_score
from sklearn.metrics import recall_score
from sklearn.metrics import confusion_matrix
import numpy as np


class ModelEvaluation:

    def __init__(self, actual, predicted):

        self.actual = actual
        self.predicted = predicted

    def accuracy(self):

        return accuracy_score(
            self.actual,
            self.predicted
        )

    def precision(self):

        return precision_score(
            self.actual,
            self.predicted,
            average="macro",
            zero_division=0
        )

    def recall(self):

        return recall_score(
            self.actual,
            self.predicted,
            average="macro",
            zero_division=0
        )

    def false_positive_rate(self):

        cm = confusion_matrix(
            self.actual,
            self.predicted
        )

        fp = cm.sum(axis=0) - np.diag(cm)

        fn = cm.sum(axis=1) - np.diag(cm)

        tp = np.diag(cm)

        tn = cm.sum() - (fp + fn + tp)

        fpr = fp / (fp + tn)

        return np.mean(fpr)