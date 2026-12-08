import numpy as np

def roc_curve(y_true: list, y_score: list) -> dict:
    """
    Returns a dictionary with fpr, tpr, and thresholds.
    """
    y_true = np.asarray(y_true)
    y_score = np.asarray(y_score)
    indices = np.argsort(y_score)[::-1]
    sorted_y_true = y_true[indices]
    sorted_y_score = y_score[indices]
    fpr = []
    tpr = []
    thresold = []
    fpr.append(0)
    tpr.append(0)
    thresold.append(np.inf)
    distinct_indices = np.where(np.diff(sorted_y_score) != 0)[0]
    theresold_indices = np.r_[distinct_indices,len(sorted_y_score) - 1]
    for i in theresold_indices:
        tp = 0
        fp = 0
        tn = 0
        fn = 0
        for j in range(i+1,len(sorted_y_true)):
            if sorted_y_true[j] == 0 and sorted_y_score[j] != sorted_y_score[i]:
                tn += 1
            else:
                fn +=1
        for k in range(i+1):
            if sorted_y_true[k] == 1:
                tp +=1
            else:
                fp += 1
        tpr.append(tp/(tp + fn))
        fpr.append(fp/(tn + fp))
        thresold.append(sorted_y_score[i])
    return {"fpr": fpr, "tpr": tpr, "thresholds": thresold}