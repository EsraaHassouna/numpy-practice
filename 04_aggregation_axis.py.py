#NumPy
#Statistics
#Aggregation (sum,min,max,mean)
import numpy as np


stu=[
    [80, 90, 75],
    [95, 85, 90],
    [70, 80, 88]
    ]

stuArray=np.array(stu)
print(stuArray)


################Mean##################

#this to calc the mean of all the students
stuArrayMean=np.mean(stuArray)
print(stuArrayMean)


#to get the mean of each student use axis=1 parameter
#Axis=1 bec. we need to get the mean of the grades
#of each stu which is stored in row

stuMean=np.mean(stuArray,axis=1)
print("the mean of each student",stuMean)

#########Max##########

#axis=0 bec i need to get all max grade in each subject 
#so we use columns
maxGrade=np.max(stuArray, axis=0)
print("max of each column",maxGrade)


#########Min############

#axis=0 bec i need to get all mini grade in each subject 
#so we use columns
minGrade=np.min(stuArray,axis=0)
print("min of each column",minGrade)


stuMean=np.mean(stuArray, axis=0)
print("mean of each subject",stuMean)


maxStuGrade=np.max(stuArray,axis=1)
print("each student max grade",maxStuGrade)

minGradeSub=np.min(stuArray,axis=0)
print("minimum grade of each subject",minGradeSub)