# open this file and the jupyter terminal 
# :vnew term://jupyter-console
import numpy as np

def encrypt(data):
    """
    takes a numpy array, encrrypt its
    by subtracting 3, multiplying by 2 and then transposing
    
    return the result
    """
    pass

def decrypt(data):
    """
    decrypt the data from enrypt fucntion

    return decrypted data
    """
    pass

def get_big_data():
    """
    this returns the matrix in whihc the bottom 4x4 matrix was decrypted
    """
    a = np.random.random((10, 10))
    return a

def decrypt_bottom_right(big_data):
    """
    gets the big_data from get_big_data()
    decrypts the bottom 4x4 matrix using decrypt()
    """
    # what is slicing? 
    pass
