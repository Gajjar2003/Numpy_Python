import numpy as np

print("**********Employee Salary Analysis System**********")

emp_id = np.array([101, 102, 103, 104, 105])

Employes =np.array(["Jenil","Meet","Abhi","Prem","Tokker"])

salary = np.array([32900,45100,54100,65000,75800])

Depratment = np.array(["IT","Sale","Acoounting","HR","Opareter"])


print("Employee Id :",emp_id)
print("Employees Name :",Employes)
print("Employees Salary : ",salary)
print("Employees Depratment : ",Depratment)


add_id = int(input("Enter Your Employee ID : "))
add_Employees = input("Enter Your Employess Name : ")
add_salary = int(input("Enter your Employee Salary : "))
add_Depratment = (input("Enter Your Employee Depratment : "))

new_id = np.append(emp_id,add_id)
new_name = np.append(Employes,add_Employees)
new_salary = np.append(salary,add_salary)
new_Department = np.append(Depratment,add_Depratment)

print(new_id,new_name,new_salary,new_Department)



for i in range(len(new_id)):
    print(f"{new_id[i]}\t{new_name[i]}\t{new_salary[i]}\t\t{new_Department[i]}")



print("Total Salary : ",np.sum(new_salary))
print("Minimum Salary : ",np.min(new_salary))
print("Maxmun Salary : ",np.max(new_salary))
print("Avarage Salary : ",np.mean(new_salary))

print("------Department-wise Salary Analysis------")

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


rank = np.argsort(new_salary)[::-1]

for i in range(len(rank)):
    index = rank[i]
    print("Rank" , i+1,"Name :" ,new_name[index],"Salary : ",new_salary[index],"Department : ",new_Department[index])


search_id = int(input("Enter Your Id : "))

index = np.where(new_id == search_id)[0]
if len(index) > 0:
    i =index[0]

    print("Employee ID:", new_id[i])
    print("Employee Name:", new_name[i])
    print("Employee Salary:", new_salary[i])
    print("Employee Department:", new_Department[i])

else:
    print("Employee Not Found!")



update_id = int(input("Enter Employee ID: "))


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


