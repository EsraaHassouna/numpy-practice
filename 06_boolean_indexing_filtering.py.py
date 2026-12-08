#boolean indexing & filtering 

#dataset
#1-condition 2-elemnent wise 3-boolean mask 4-boolean indexing



import numpy as np

grades = np.array([80, 95, 70, 88, 60, 92])

#[grades>=80] this step called boolean mask
#the output list of true and fales values 
#if you need the values itself
#grades[grades>=80]

#this step called filtering grades with the conditions
grater=grades[grades>=80] #this step called filtering
print(grater)

#np.sum with boolean mask retuns all the tures value summed
#[False, True, False, False, False, True]
#0 + 1 + 0 + 0 + 0 + 1
#numer of elemnts with true value
print(np.sum(grater>90))
print(np.sum(grades<80))




'''
print(grades-grater)
element-wise subtraction (the both arrays should have the same shape
otherwise numpy will return value error
'''

#multiple conditions



#using indexing

conditionalGrades=grades[(grades>80)&(grades<90)]
print(conditionalGrades)

conditionGrades=grades[(grades>90)|(grades<70)]
print(conditionGrades)


condiGrades=grades[~(grades>80)]
print(condiGrades)
