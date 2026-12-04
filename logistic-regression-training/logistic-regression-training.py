import numpy as np

def _sigmoid(z: np.ndarray) -> np.ndarray:
    """
    Returns elementwise sigmoid values.
    """
    return np.where(z >= 0, 1/(1+np.exp(-z)), np.exp(z)/(1+np.exp(z)))

def train_logistic_regression(X: np.ndarray, y: np.ndarray, lr: float = 0.1, steps: int = 1000) -> tuple[np.ndarray, float]:
    """
    Returns the trained weights and bias as (w, b).
    """
    w = np.zeros(X[0].size)
    b = 0.0
    n = y.size
    for step in range(steps):
        p = _sigmoid(X @ w + b)
        d_w = - (X.T @ (y - p))/n
        d_b = -np.sum(y - p)/n
        w = w - lr * d_w
        b = b - lr * d_b
    return (w,b)
        
         
        
    