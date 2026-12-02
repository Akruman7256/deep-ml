import numpy as np

def simple_conv2d(input_matrix: np.ndarray, kernel: np.ndarray, padding: int, stride: int):
    input_height, input_width = input_matrix.shape
    kernel_height, kernel_width = kernel.shape

    # first is to pad the input matrix, based on the padding value

    input_pad = np.pad(input_matrix, pad_width=padding, mode='constant',constant_values=0)

    output_height = (input_height + 2*padding - kernel_height) // stride + 1
    output_width = (input_width + 2*padding - kernel_width) // stride +1

    output_matrix = np.zeros((output_height,output_width), dtype = float)

    for i in range(output_height):
        for j in range(output_width):
            r_start = i*stride
            c_start = j*stride

            region = input_pad[
                r_start : r_start + kernel_height,
                c_start : c_start + kernel_width
            ]
            output_matrix[i, j] = np.sum(region * kernel)

    return output_matrix
