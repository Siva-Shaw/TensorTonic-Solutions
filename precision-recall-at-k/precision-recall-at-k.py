def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    count = 0
    for i in range(k):
        if recommended[i] in relevant:
            count += 1
    return (count/k, count/len(relevant))