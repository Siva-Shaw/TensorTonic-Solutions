import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    X = np.asarray(X)
    mean_vector = np.mean(X,axis = 0)
    center_values = X - mean_vector
    cov = (center_values.T @ center_values)/(X.shape[0] - 1)
    return cov
    