The zombies are in fact actually bad numpy arrays. To stop the spread of zombies, we must deactivate them. Zombies are deactivated by multiplying the zombie arrays with a numpy array full of zeros from the left (matrix multiplication from the left). 

Write a function that deactivates the zombie arrays, based on a zombie array as an input argument to the deactivation function. Beware that zombie arrays have variable dimensions. 

Think carefully about which dimensions in the zombie array and the neutralisation array need to align so that matrix multiplication actually works (np.shape!).

Test your function by creating a numpy array with random entries and then deactivating it with your function.

Then move to level_1
