import numpy as np

def leaky_relu(x: list | float, alpha: float = 0.01) -> np.ndarray:
    """
    Returns elementwise Leaky ReLU values as a NumPy array matching the input shape.
    """
    output = []
    for xi in x:
        if xi < 0:
            output.append(xi * alpha)
        else:
            output.append(float(xi))
    return np.array(output)