import numpy as np

def bootstrap_mean(x: list, n_bootstrap: int = 1000, ci: float = 0.95, seed: int = 0) -> dict:
    """
    Returns a dictionary with bootstrap_mean, lower, and upper.
    """
    rng = np.random.default_rng(seed)
    mean = 0
    b_mean = []
    alpha = (1-ci)/2 
    for i in range(n_bootstrap):
        samples = rng.choice(x,size=len(x))
        mean = np.mean(samples)
        b_mean.append(mean)
    bootstrap_mean = np.mean(b_mean)
    lower = np.quantile(b_mean,alpha)
    upper = np.quantile(b_mean, 1- alpha)
    return {"bootstrap_mean": bootstrap_mean, "lower": lower, "upper": upper}
        
        