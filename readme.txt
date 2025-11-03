a) Now that all the zombies have been deactivated, we must try to save the data that the zombies tried to destroy. Zombie arrays encrypted our data by doing the following: They subtracted 3 from each entry, then multiplied by two and then transposed the array. 

Undo the encryption that the zombies subjected our arrays to. Think carefully about the order of operations. 

Hint: All of this works completely without for-loops. Numpy is smart and very efficient, use it to its fullest. 

Test functionality of your decryption function by first encrypting some randomly generated numpy array with a function that you should also write and then decrypting it using your new numpy decryption function. 

b) The zombies encrypt our data in a very specific way though: They always only encrypt the bottom right 4x4 matrix using the encryption algorithm from before and leave the rest of our data untouched. Use your decryption function to only decrypt the actually encrypted parts of our data (Note that our data arrays necessarily need to be larger than or equal to 4x4 matrices.)


Then move to level_1
