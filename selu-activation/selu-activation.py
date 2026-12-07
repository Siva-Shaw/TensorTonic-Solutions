import math

def selu(x: list) -> list:
    """
    Returns SELU values. Rounding to four decimal places is optional.
    """
    selus = []

    for value in x:
        if value > 0:
            selus.append(value * 1.0507)
        else:
            selus.append(1.0507 * 1.6733 * (math.exp(value) - 1))
    return selus