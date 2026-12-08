#Numpy 
#Final_Revesion


import numpy as np


#5x3      
grades = np.array([
    [80, 90, 75],
    [95, 85, 90],
    [70, 80, 88],
    [60, 75, 65],
    [92, 95, 98]
])

print('shape=',np.shape(grades))
print('dimintions=',np.ndim(grades))
print('dataType=',grades.dtype)

#mean of grades of each student
gradesMean=np.mean(grades,axis=1)
print('mean grades for each student',gradesMean)
'''
#Maximum grade for each subject
MaxSubjectGrade=np.max(grades,axis=0)
print('Maximum grade in each subject',MaxSubjectGrade)


#Boolean mask
#if we use [grades>=85] 
#output list of true and fales values 
#if you need the grades itself
#grades[grades>=85] or mask=gardes>=85 

print('grades more than or equal 85',grades[grades>=85])

#sort all grades dec
sortedGrades=np.sort(grades,axis=1)[:, ::-1]
print('sorted grades asc',sortedGrades)


uniquegardes,counts=np.unique(grades,return_counts=True)
print('the uniques are\n',uniquegardes,'\n and the counts are \n',counts)


reshapeGrades=np.reshape(grades,[3,5])
print('reshaped',reshapeGrades)
print(grades)

'''
avrGardes=np.mean(grades,axis=1)
avrGardes=avrGardes.reshape(5,1)
print(avrGardes)
mul=grades*avrGardes
print("the multiplied avr",(mul+0.5).astype(int))



