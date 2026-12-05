import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    arr = np.array(y)
    entropy = 0
    classes, counts = np.unique(arr, return_counts = True)
    for i in range(len(classes)):
        pi = counts[i]/len(y)
        entropy += pi * np.log2(pi)
    return -entropy
        