import numpy as np

def softmax(x: list) -> np.ndarray:
    """
    Returns stable softmax probabilities as a NumPy array matching the shape of x.
    """
    x = np.asarray(x)
    m = np.max(x,axis = -1,keepdims = True)
    xi = x - m
    exp = np.exp(xi)
    p =exp / np.sum(exp,axis = -1, keepdims = True)
    return p