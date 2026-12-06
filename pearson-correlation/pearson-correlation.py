import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    X = np.array(X)
    cov_matrix = np.cov(X,rowvar = False)
    sigma_vector = np.std(X,axis = 0,ddof=1)
    corr = cov_matrix/np.outer(sigma_vector , sigma_vector.T)
    return corr
    
    
    