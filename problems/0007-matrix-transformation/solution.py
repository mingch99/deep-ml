import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:
    np_a = np.array(A)
    np_t = np.array(T)
    np_s = np.array(S)

    if np.linalg.det(np_t) == 0 or np.linalg.det(np_s) == 0:
        return -1

    transformed_matrix = np.linalg.inv(np_t) @ np_a @ np_s

    return transformed_matrix.tolist()