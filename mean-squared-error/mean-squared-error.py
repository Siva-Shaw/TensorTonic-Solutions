import numpy as np

def mean_squared_error(y_pred: list, y_true: list) -> float:
    """
    Returns the error as a float.
    """
    difference = np.array([(x-x_true)**2 for i, x in enumerate(y_pred) for j, x_true in enumerate(y_true) if i == j])
    mse = np.sum(difference)/len(y_pred)
    return mse