#Data Science
#numby
import numpy as np

# ndim, shape, size
#Indexing & Slicing.
#Pairwise Indexing وCross-selection.
#sum() وفهم axis=0 وaxis=1.

'''    
stu=[
    [80, 90, 75],
    [95, 85, 90],
    [70, 80, 88]
    ]
#list*2 multiply the number of items in the list by 2
#each ;ist will contain 6 lists not only 3
print("this multiply for list",stu*2)



stuArray=np.array(stu)
print("the array is ",stuArray)



#array*2 multiply the valeue of each item by 2
#each list will contain 3 lists
#vectorization
print("this multiply for array",stuArray*2)



#number of rows in the array
print("number of dimintions",stuArray.ndim)

#matrex of (()) number of (rows,columns)
print("the shape",stuArray.shape)

#number of items
print("the size",stuArray.size)

#<sclicing and indexing

print("the index of the 88 grade is ",stuArray[2,2])
print(stuArray[1,:])
print(stuArray[:,2])


#And is comparision operator in bythos so not correct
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



'''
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

#the sum of all columns axis 0
#will be shape in (3,0) 3 rows with one column
#in numpy the retrun will be in 1-d array (value,)
#if you want to keep dimentions try keepdims=True
new=np.sum(stuArray, axis=0)
print("the sum of all columns ",new)
print(new.shape)
result = np.sum(stuArray, axis=0, keepdims=True)
print("ther dimintional result",result)



'''

#the sum of all rows axis 1
#will be shape in (3,0) 3 rows with one column
#in numpy the retrun will be in 1-d array (value,)
#if you want to keep dimentions try keepdims=True

neww=np.sum(stuArray, axis=1)
print(neww)
print("the sum of all rows ",neww.shape)
result = np.sum(stuArray, axis=1, keepdims=True)
print("the dimintional result",result)

'''