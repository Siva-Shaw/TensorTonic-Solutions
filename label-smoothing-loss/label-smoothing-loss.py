import math

def label_smoothing_loss(predictions: list, target: int, epsilon: float) -> float:
    """
    Returns cross-entropy loss for the smoothed target distribution.
    """
    loss = 0
    for i in range(len(predictions)):
        q = epsilon/len(predictions)
        if i == target:
            q += (1 - epsilon)
            loss += q * math.log(predictions[i])
        else:
            loss += q * math.log(predictions[i])
    return -loss