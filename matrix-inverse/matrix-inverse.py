import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    # Write code here
    A = np.array(A)
    A = A.astype("float64")
    A_copy = A.copy()
    A_inverse = np.zeros(shape=A.shape).astype("float64")
    for i in range(A.shape[0]):
        A_inverse[i][i] = 1
    I = A_inverse.copy()
    for col_idx in range(A.shape[1]):
        for row_idx in  range(A.shape[0]):
            if col_idx == row_idx:
                A_inverse[row_idx] /= A[row_idx][col_idx]
                A[row_idx] /= A[row_idx][col_idx]
            else:
                if A[col_idx][col_idx] == 1:
                    A_inverse[row_idx] -= A[row_idx][col_idx] * A_inverse[col_idx]
                    A[row_idx] -= A[row_idx][col_idx] * A[col_idx]
                else:
                    A_inverse[row_idx] -= A[row_idx][col_idx] / A[col_idx][col_idx] * A_inverse[col_idx]
                    A[row_idx] -= A[row_idx][col_idx] / A[col_idx][col_idx] * A[col_idx]

    # print(np.dot(A, A_inverse))
    if (np.dot(A_copy, A_inverse) != I).all():
        return None
    return A_inverse
                    
    pass