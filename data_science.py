# open this file and the jupyter terminal 
# :vnew term://jupyter-console
import numpy as np

def get_sim_data(n):
    """
    return the data from the simluation.
    n is the amount of samples you want
    """
    return np.random.normal(loc=0, scale=1, size=n)

def get_exp_data(n):
    """
    return the data from the experiments.
    n is the amount of samples you want
    """
    return np.random.normal(loc=0.5, scale=1, size=n)

def compare_means(a, b):
    """
    Calculate the mean and standard deviation of the mean for two arrays,
    and check if the mean of the other array lies within mean ± 3 * std_err.
    """

