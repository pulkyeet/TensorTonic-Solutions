import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    r = len(A)
    c = len(A[0])

    T = [[0]*r for _ in range(c)]
    for i in range(c):
        for j in range(r):
            T[i][j] = A[j][i]

    return T