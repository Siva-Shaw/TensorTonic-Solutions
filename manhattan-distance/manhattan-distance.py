import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    distance = [abs(xi - yi) for i, xi in enumerate(x) for j, yi in enumerate(y) if i == j]
    return np.sum(distance)