from sedna.common.class_factory import ClassType, ClassFactory

__all__ = ["avg_latency_s"]


@ClassFactory.register(ClassType.GENERAL, alias="avg_latency_s")
def avg_latency_s(y_true, y_pred):
    return round(sum(p["latency"] for p in y_pred) / len(y_pred), 3)
