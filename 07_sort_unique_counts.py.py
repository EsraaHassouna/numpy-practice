#numpy 
#sorting()
#uniqe
import numpy as np
grades = np.array([80, 95, 70, 88, 60, 92])

#Reverse slicing not sorted reverse grades[::-1]
#dec order array sort np.sort(grades)[::-1]
#axis=0 each column will be sorted
#axis=1 each row will be sorted


sortedGrades=np.sort(grades)[::-1]
print(sortedGrades)


scores=np.array([
 [90, 80, 75],
 [95, 90, 85],
 [88, 80, 70]
])

#reverse sclising
scores[::-1]
#sorting rows dec
sortedScores=np.sort(scores,1)[:, ::-1]
print(sortedScores)

#uniqe()
grades = np.array([80, 90, 80, 70, 90, 80, 95])

uniqueGrades = np.unique(grades)
print(uniqueGrades)

##uniqe(counts=true )

ages = np.array([3, 4, 3, 5, 4, 3, 6, 5, 4])

uniqueAges,counts = np.unique(ages,return_counts=True)
print(uniqueAges)
print(counts)


