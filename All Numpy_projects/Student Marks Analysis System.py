# Student Marks Analysis System Project
# Project features:No.	Feature
# 1	Student Marks Create
# 2	Display All Students
# 3	Calculate Total Marks
# 4	Calculate Percentage
# 5	Calculate Average
# 6	Find Highest Marks
# 7	Find Lowest Marks
# 8	Calculate Grades
# 9	Pass / Fail Analysis
# 10	Subject-wise Analysis
# 11	Student Ranking
# 12	Sort Student Marks
# 13	Find Specific Student



import numpy as np

print("Student Marks Analysis System Project")

# Student Name Create

Students = np.array(["Jenil","Vraj","Yug","Ravi","Aniket"])

# 	Student Marks Create

Marks = np.array([[80,89,86,90,75],[90,99,98,89,91],[88,87,83,82,81],[74,75,76,71,70],[30,35,37,39,31]])

print("\nEnter Your Student Name : ")
print(Students)

print("\nEnter Your Marks : ")
print(Marks)


# Student Subject Create

Subject = np.array(["Python","Numpy","Django","Html","Java"])

print("-------- Student Details-------")

for i in range(len(Students)):
  print("\nStuden Name : ",Students[i])
  print("\nStuden Marks : ",Marks[i])
  print("\nStuden Subject : ",Subject)


# Calculate Total Marks

print("\n-------- Total marks----------")

total = np.sum(Marks,axis=1)
print(total)

for i in range(len(Students)):
  print(Students[i], "=" ,total[i])


# Calculate Percentage

print("------Student Percentage-----")

percentage = (total / 500) * 100

for i in range(len(Students)):
  print(Students[i], "=",percentage[i], "%")


print("-------Calculate Average-------")

average = np.mean(Marks,axis=1)
for i in range(len(Students)):
  print(Students[i],"=",average[i])


print("-------Find Highest Marks------")

highest = np.max(Marks,axis=1)

for i in range(len(Students)):
  print(Students[i] , "=" ,highest[i])


print("------Find Lowest Marks------")

lowest = np.min(Marks,axis=1)

for i in range(len(Students)):
  print(Students[i], "=", lowest[i])


print("------	Calculate Grades-------")

grades = np.where(percentage >= 90, "A",
         np.where(percentage >=80, "B",
         np.where(percentage >=70 ,"C",
         np.where(percentage >=60, "D","F"))))

for i in range(len(Students)):
  print(Students[i],"percentage : ",percentage[i], "Grades : ", grades[i])


print("------	Pass / Fail Analysis--------")

reuslt = np.all(Marks >= 35 , axis=1)

for i in range(len(Students)):
  if reuslt[i]:
    print(Students[i],"= Pass")
  else:
    print(Students[i],"= Fail")


print("--------Subject-wise Analysis---------")

total = np.sum(Marks, axis=0)

average = np.mean(Marks, axis=0)

highest = np.max(Marks, axis=0)

lowest = np.min(Marks, axis=0)



for i in range(len(Subject)):

    print("\nSubject:", Subject[i])
    print("Total Marks:", total[i])
    print("Average Marks:", average[i])
    print("Highest Marks:", highest[i])
    print("Lowest Marks:", lowest[i])



print("---------Student Ranking---------")

student_total = np.sum(Marks, axis=1)

ranking = np.argsort(student_total)[::-1]

for i in range(len(Students)):
    index = ranking[i]

    print("Rank:", i + 1,
          "Student:", Students[index],
          "Total Marks:", student_total[index])
    

print("-------Ascending Order-------")

ascending = np.argsort(student_total)

for i in ascending:
    print(Students[i], "=", student_total[i])

print("-------Descending Order-------")

descending = np.argsort(student_total)[::-1]

for i in descending:
    print(Students[i], "=", student_total[i])



print("\n------- Find Specific Student -------")

search_name = input("Enter Student Name: ")

index = np.where(Students == search_name)[0]

if len(index) > 0:

    i = index[0]

    print("\nStudent Found!")

    print("Student Name:", Students[i])
    print("Subject Names:", Subject)
    print("Student Marks:", Marks[i])
    print("Total Marks:", np.sum(Marks[i]))
    print("Percentage:", percentage[i], "%")
    print("Average:", np.mean(Marks[i]))

    grade = np.where(percentage[i] >= 90, "A",
             np.where(percentage[i] >= 80, "B",
             np.where(percentage[i] >= 70, "C",
             np.where(percentage[i] >= 60, "D", "F"))))

    print("Grade:", grade)

else:
    print("Student Not Found!")


