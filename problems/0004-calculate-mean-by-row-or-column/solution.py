import numpy as np

def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    arr = np.array(matrix)
    row,column = arr.shape
    
    sum_r = 0
    sum_c = 0
    means = []

    if mode=="row":
        for i in range(0,row):
            mean_i = np.mean(arr[i,:])
            means.append(float(mean_i))
    elif mode=="column":
        for j in range(0,column):
            mean_j = np.mean(arr[:,j])
            means.append(float(mean_j))

    return means