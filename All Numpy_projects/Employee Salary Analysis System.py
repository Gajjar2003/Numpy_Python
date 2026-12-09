
import numpy as np

print("**********Employee Salary Analysis System**********")

emp_id = np.array([101, 102, 103, 104, 105])

Employes = np.array(["Jenil", "Meet", "Abhi", "Prem", "Tokker"])

salary = np.array([32900, 45100, 54100, 65000, 75800])

Depratment = np.array(["IT", "Sale", "Acoounting", "HR", "Opareter"])


print("Employee Id :", emp_id)
print("Employees Name :", Employes)
print("Employees Salary :", salary)
print("Employees Depratment :", Depratment)


# 1. Add Employee

add_id = int(input("Enter Your Employee ID : "))
add_Employees = input("Enter Your Employees Name : ")
add_salary = int(input("Enter Your Employee Salary : "))
add_Depratment = input("Enter Your Employee Department : ")

new_id = np.append(emp_id, add_id)
new_name = np.append(Employes, add_Employees)
new_salary = np.append(salary, add_salary)
new_Department = np.append(Depratment, add_Depratment)


# 2. Display All Employees

print("\n------ All Employees ------")

for i in range(len(new_id)):
    print(f"{new_id[i]}\t{new_name[i]}\t{new_salary[i]}\t{new_Department[i]}")


# 3. Calculate Total Salary

print("\nTotal Salary :", np.sum(new_salary))


# 4. Calculate Average Salary

average_salary = np.mean(new_salary)

print("Average Salary :", average_salary)


# 5. Find Highest Salary

print("Maximum Salary :", np.max(new_salary))


# 6. Find Lowest Salary

print("Minimum Salary :", np.min(new_salary))


# 7. Department-wise Salary Analysis

print("\n------ Department-wise Salary Analysis ------")

unique_dept = np.unique(new_Department)

for dept in unique_dept:

    dept_index = np.where(new_Department == dept)

    dept_salary = new_salary[dept_index]

    total = np.sum(dept_salary)

    average = np.mean(dept_salary)

    count = len(dept_salary)

    print("\nDepartment:", dept)
    print("Total Employees:", count)
    print("Total Salary:", total)
    print("Average Salary:", average)


# 8. Employee Salary Ranking

print("\n------ Employee Salary Ranking ------")

rank = np.argsort(new_salary)[::-1]

for i in range(len(rank)):

    index = rank[i]

    print("Rank", i+1,
          "Name:", new_name[index],
          "Salary:", new_salary[index],
          "Department:", new_Department[index])


# 9. Search Employee

search_id = int(input("\nEnter Your ID : "))

index = np.where(new_id == search_id)[0]

if len(index) > 0:

    i = index[0]

    print("Employee ID:", new_id[i])
    print("Employee Name:", new_name[i])
    print("Employee Salary:", new_salary[i])
    print("Employee Department:", new_Department[i])

else:
    print("Employee Not Found!")


# 10. Update Employee Salary

update_id = int(input("\nEnter Employee ID: "))

index = np.where(new_id == update_id)[0]

if len(index) > 0:

    i = index[0]

    print("Employee Name:", new_name[i])
    print("Old Salary:", new_salary[i])

    updated_salary = int(input("Enter New Salary: "))

    new_salary[i] = updated_salary

    print("\nSalary Updated Successfully!")

    print("Employee Name:", new_name[i])
    print("Updated Salary:", new_salary[i])

else:
    print("Employee Not Found!")


# 11. Delete Employee

print("\n------ Delete Employee ------")

search_id = int(input("Enter Employee ID to Delete: "))

index = np.where(new_id == search_id)[0]

if len(index) > 0:

    i = index[0]

    print("Employee Name:", new_name[i])
    print("Employee Salary:", new_salary[i])

    new_id = np.delete(new_id, i)
    new_name = np.delete(new_name, i)
    new_salary = np.delete(new_salary, i)
    new_Department = np.delete(new_Department, i)

    print("\nEmployee Deleted Successfully!")

    print("\n------ Updated Employee List ------")

    for i in range(len(new_id)):
        print(
            new_id[i],
            new_name[i],
            new_salary[i],
            new_Department[i]
        )

else:
    print("Employee Not Found!")


# 12. Find Top 3 Highest Salary

print("\n------ Top 3 Highest Salary ------")

top_salary = np.argsort(new_salary)[::-1][:3]

for i in range(len(top_salary)):

    index = top_salary[i]

    print("Rank:", i+1)
    print("Employee Name:", new_name[index])
    print("Salary:", new_salary[index])
    print("Department:", new_Department[index])


# 13. Find Employees Above Average Salary

print("\n------ Employees Above Average Salary ------")

average_salary = np.mean(new_salary)

above_average = np.where(new_salary > average_salary)[0]

for i in above_average:

    print("Employee Name:", new_name[i])
    print("Salary:", new_salary[i])


# 14. Find Employees Below Average Salary

print("\n------ Employees Below Average Salary ------")

below_average = np.where(new_salary < average_salary)[0]

for i in below_average:

    print("Employee Name:", new_name[i])
    print("Salary:", new_salary[i])


# 15. Calculate Annual Salary

print("\n------ Annual Salary Calculation ------")

annual_salary = new_salary * 12

for i in range(len(new_id)):

    print("Employee Name:", new_name[i])
    print("Monthly Salary:", new_salary[i])
    print("Annual Salary:", annual_salary[i])
    print("--------------------------")
