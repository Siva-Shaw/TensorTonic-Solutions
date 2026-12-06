import math

def log_loss(y_true: list, y_pred: list, eps: float = 1e-15) -> list:
    """
    Returns a list of loss values.
    """
    losses = []
    for i in range(len(y_true)):
        p_cap = min(1 - eps, max(eps,y_pred[i]))
        loss = -((y_true[i]*math.log(p_cap)) + (1-y_true[i])* math.log((1-p_cap)))
        losses.append(loss)
    return losses