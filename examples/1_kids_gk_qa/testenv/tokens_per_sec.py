from sedna.common.class_factory import ClassType, ClassFactory

__all__ = ["tokens_per_sec"]


@ClassFactory.register(ClassType.GENERAL, alias="tokens_per_sec")
def tokens_per_sec(y_true, y_pred):
    return round(sum(p["tokens_per_sec"] for p in y_pred) / len(y_pred), 1)
