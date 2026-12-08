#DS
#numpy
#datatype

import numpy as np

grades = np.array([80, 90, 75, 95])


#range od datatype vs mimory allocation 
#dtype=datatype
#int32
print(grades.dtype)


values = np.array([1.5, 2.5, 3.5])
#defult float64 float32 not accurate with decimals
print(values.dtype)

#for accurate decimal functions as the finantial methods or functions
#we should choose decimal datatype manually
#or we should use the number as int same as we do with money 
from decimal import Decimal
x = Decimal('100.50')
print(type(x))


#data type conversion
#asctype()
grades = np.array([80, 90, 75])

floatGrades = grades.astype(float)

print(floatGrades)
print(floatGrades.dtype)

#Note that conversion from float to int
#Trancation with out rounding to the dicimal it removes all the decimals 
numbers = np.array([1.8, 2.5, 3.9])

intNumbers = numbers.astype(int)

print(intNumbers)
#[1,2,3]



