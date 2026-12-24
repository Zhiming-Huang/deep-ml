import numpy as np
def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    a = np.array(a)
    b = np.array(b)

    return np.sqrt(np.sum((a-b)**2))
