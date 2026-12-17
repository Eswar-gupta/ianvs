import re

from sedna.common.class_factory import ClassType, ClassFactory

__all__ = ["accuracy"]


def _normalize(text):
    text = re.sub(r"[^a-z0-9]+", " ", str(text).lower())
    return f" {text.strip()} "


def is_correct(expected, prediction):
    said = _normalize(prediction)
    return any(_normalize(alias) in said for alias in str(expected).split("|"))


@ClassFactory.register(ClassType.GENERAL, alias="accuracy")
def accuracy(y_true, y_pred):
    marks = [is_correct(truth, pred["answer"]) for truth, pred in zip(y_true, y_pred)]
    for truth, pred, ok in zip(y_true, y_pred, marks):
        if not ok:
            print(f"  WRONG  expected={truth!r}  got={pred['answer']!r}")
    return round(sum(marks) / len(marks), 4) if marks else 0.0
