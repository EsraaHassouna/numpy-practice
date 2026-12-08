#DS 
#numpy
#vectorization
#Broadcastiong
import numpy as np


#do the same math operation in all elements in the array without looping




#vectorization sum with 10 of all the lements in the array in one step
numbers = np.array([10, 20, 30, 40])

result = numbers + 10

print(result)


#looping
numbers = [10, 20, 30, 40]

result = []

for n in numbers:
    result.append(n + 10)

print(result)



#examples
grades = np.array([60, 70, 80, 90, 100])

adding = grades+5
print("after adding 5 to all elements",adding)

mult=grades*2
print("after mult",mult)

#Broadcastion
#Element-wise Operation 
#Broadcasting along the Columns
#to be back












