#Data Science
#numpy
import numpy as np

# ndim, shape, size
#Indexing & Slicing.
#Pairwise Indexing & Cross-selection.
#sum() - axis=0 - axis=1.

stu=[
    [80, 90, 75],
    [95, 85, 90],
    [70, 80, 88]
    ]
#list*2 multiply the number of items in the list by 2
#each list will contain 6 lists not only 3
print("this multiply for list",stu*2)



stuArray=np.array(stu)
print("the array is ",stuArray)



# array * 2 doubles each value (same shape, 3x3) -> vectorization
#vectorization
print("this multiply for array",stuArray*2)



# number of dimensions (2 here: rows and columns)
print("number of dimintions",stuArray.ndim)

#matrix of (()) number of (rows,columns)
print("the shape",stuArray.shape)

#number of items
print("the size",stuArray.size)

#<sclicing and indexing

print("the index of the 88 grade is ",stuArray[2,2])
print(stuArray[1,:])
print(stuArray[:,2])

# `and` fails with arrays; `&` is bitwise AND (used with boolean masks)
print(stuArray[0,:]&stuArray[2,:])

#Fancy Indexing
#if you need both rows in new array ar both columns

print("the first and third rows ",stuArray[[0,2],:])

#######Advanced selection#########

#the output row with row and column with comlumn
#only 2 items will return
#pairwise indexing
print(stuArray[[0,2],[0,2]])

#to get array of 2 rows and 2 columns 
#4 items will be returned
#cross-selection:
print(stuArray[np.ix_([0,2], [0,2])])



#########NumPy Operations#########


stuArray = np.array([
    [80, 90, 75],
    [95, 85, 90],
    [70, 80, 88]
])


#basic math operations
print(np.sum(stuArray))
print(np.mean(stuArray))
print(np.max(stuArray))
print(np.min(stuArray))

# axis=0: sum down the rows, one result per column
# result: [245, 255, 253], shape (3,)
# keepdims=True keeps the 2D shape: shape (1, 3)
new = np.sum(stuArray, axis=0)
print("the sum of all columns ", new)
print(new.shape)
result = np.sum(stuArray, axis=0, keepdims=True)
print("the dimensional result", result)


# axis=1: sum across the columns, one result per row
# result: [245, 270, 238], shape (3,)
# keepdims=True keeps the 2D shape: shape (3, 1) -> 3 rows, 1 column
neww = np.sum(stuArray, axis=1)
print(neww)
print("the sum of all rows ", neww.shape)
result = np.sum(stuArray, axis=1, keepdims=True)
print("the dimensional result", result)
