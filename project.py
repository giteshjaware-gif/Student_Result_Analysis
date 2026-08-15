'''
=========================================
      STUDENT RESULT ANALYSIS
=========================================
'''
import numpy as np

num=int(input("ENTER TOTAL NUMBER OF STUDENTS="))
print("TOTAL STUDENTS = ",num)

students=np.random.randint(1,101,(num))
print(students)

print("AVERAGE MARKS=",np.mean(students))
print("HIGHEST MARKS=",np.max(students))
print("LOWEST MARKS=",np.min(students))
print("MEDIAN MARKS=",np.median(students))
print("STANDARD DEVIATION=",np.std(students))

pass_students=len(students[students>=39])
print("NUMBER OF STUDENTS PASS=",pass_students)
fail_students=len(students[students<39])
print("NUMBER OF STUDENTS FAIL=",fail_students)
percentage=(pass_students/num)*100
print("PASS PERCENTAGE =",percentage)

a_grade=len(students[students>=90])
print("A GRADE STUDENTS=",a_grade)

b_grade=len(students[(students<=89) & (students>=75)])
print("B GRADE STUDENTS=",b_grade)

c_grade=len(students[(students<=74) & (students>=60)])
print("C GRADE STUDENTS=",c_grade)

d_grade=len(students[(students<=59) & (students>=39)])
print("D GRADE STUDENTS=",d_grade)

f_grade=len(students[(students<39) & (students>=0)])
print("F GRADE STUDENTS=",f_grade)

top_10=np.sort(students)[-10:][::-1]
print("TOP 10 STUDENTS MARKS",top_10)

bottom_10=np.sort(students)[:10][::1]
print("BOTTOM 10 STUDENTS MARKS",bottom_10)