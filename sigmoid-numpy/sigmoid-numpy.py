import numpy as np
import math
def sigmoid(x):
    """
    Vectorized sigmoid function.
    """
    # Write code here
    x_arr = np.asarray(x, dtype=float)
    return 1/(1+np.exp(-x_arr))