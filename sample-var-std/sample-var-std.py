import numpy as np
from functools import reduce
def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    x0 = np.mean(x)
    difference = [(xi - x0)**2 for xi in x]
    variance = reduce(lambda a,b: a+b,difference)/(len(x) - 1)
    std = np.sqrt(variance)
    return {"variance": variance, "standard_deviation": std}