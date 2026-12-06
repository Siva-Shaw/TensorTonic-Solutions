import math

def elu(x: list, alpha: float = 1.0) -> list:
    """
    Returns ELU applied elementwise to the input values.
    """
    elus = []
    for element in x:
        if element >= 0:
            elus.append(element)
        else:
            elus.append(alpha * (math.exp(element) - 1))
    return elus
            