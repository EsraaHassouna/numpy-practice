#numpy
#Reshape & transpose

import numpy as np

'''
numbers = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

#reshape this to Matrix(3,4) 4 col and 3 rows
#note number of elements before and after the oporation 
#should be equal 



#both are right
#numbers.reshape(3, 4)

numbersMatrix=np.reshape(numbers, [3,4])
print(numbersMatrix)


#Transpose
#reverse all the columns to be rows and vise versa
#Preserving the Number of Elements (num of elements are same)


#both are right
transposed = numbers.T
transposed=np.transpose(numbersMatrix)
print(transposed)
print(transposed.shape)


'''



students = np.array([
    [80, 90, 75],
    [95, 85, 90]
])

print(students.shape)

transposed=np.transpose(students)
print(transposed)
print(transposed.shape)

# Rows become Columns, and Columns become Rows
#all the grades eill be tupels in the database













