
import numpy as np

def get_uncertainty(probs):
    confidence = np.max(probs, axis=1)
    uncertain_flag = (confidence < 0.6).astype(int)
    return confidence, uncertain_flag
