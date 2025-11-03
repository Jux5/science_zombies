# open this file and the jupyter terminal 
# :vnew term://jupyter-console
import numpy as np

def generate_zombie():
    """
    generates a zombie array of random length with random values
    Returns:
        numpy.ndarray: 1D array of random length (between 1 and 20) with float values in [0,1)
    """
    length = np.random.randint(1, 100)  
    return np.random.random(size=length)    

def deactivate_zombies(zombie):
    """
    given a 1D np array that needs to be turned to all zeros by matrix mulitplication
    """
    pass
