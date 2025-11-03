# open this file and the jupyter terminal 
# :vnew term://jupyter-console
import numpy as np

def list_to_numpy_array(a):
    """
    gets a list called "a" and returns a numpy array
    """
    return np.array(a)

def showcase_numpy(a_np):
    """
    gets a numpy array and showcases some things
    Try using a 2D array
    """
    shape = np.shape(a_np)
    print(f"Zeilen : {shape[0]}")
    print(f"Spalten : {shape[1]}")
    mean = a_np.mean()
    std = a_np.std()
    print(f"Average : {mean}")
    print(f"standard deviation : {std}")
    double_a_np = a_np * 2
    changd_a_np = a_np + 1
    print(f"doubles array : \n{double_a_np}")
    print(f"plus 1 array : \n{changd_a_np}")

def showcase_matrix_vector(rows, cols):
    """
    gets rows and cols and showcase numpy
    """
    mat_ones = np.ones((rows, cols))
    mat_zeros = np.zeros((rows, cols))
    mat_eye = np.eye(max(rows, cols)) 
    mat_rand = np.random.random((rows, cols))

    vec = np.arange(1, cols + 1) 

    v_random = mat_rand @ vec

    print("np.ones matrix:")
    print(mat_ones)
    print("np.zeros matrix:")
    print(mat_zeros)
    print("np.eye (identity):")
    print(mat_eye)
    print("np.random matrix:")
    print(mat_rand)
    print(f"Vector for mat @ vec: {vec}")
    print("random matrix @ Vector result:")
    print(v_random)

