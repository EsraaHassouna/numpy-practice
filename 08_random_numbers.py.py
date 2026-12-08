#DS
#Numby
#Random

import numpy as np

#random +ve decimals from 0 to 1 4rows  and 3column
np.random.rand(4, 3)

#Standard Normal Distribution random +ve and -ve decimals from 0 to 1 4rows  and 3column
np.random.randn(4, 3)

#seed need more examples 
#for same start sequence of random numbers each time
np.random.seed(10)

#intgers randmoly from 0 to 100 included with 5rows and 3 columns 
np.random.randint(0, 101, size=(5, 3))