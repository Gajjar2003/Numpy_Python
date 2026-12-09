import numpy as np

print("********Bank Management System**********")

Account_No = np.array([101, 102, 103, 104])

Account_type = np.array(["Current", "Saving", "Saving", "Current"])

customer_name = np.array(["Vraj Patel", "Jenil Gajjar", "Ravi Prajapati", "Aniket Sharma"])

Balance = np.array([58000, 78000, 45000, 90000])


print("\n*********Display All Customers*********")

for i in range(len(customer_name)):
    print(Account_No[i], "\tAccount-Type :", Account_type[i],
          "\tCustomer-Name :", customer_name[i],
          "\tBalance :", Balance[i])


print("\n*********Search Account*********")

search_Id = int(input("Enter Your Account-No : "))

index = np.where(Account_No == search_Id)[0]

if len(index) > 0:
    i = index[0]

    print("Account Found!")
    print("Account-No :", Account_No[i])
    print("Account-Type :", Account_type[i])
    print("Customer-Name :", customer_name[i])
    print("Balance :", Balance[i])
else:
    print("Account Not Found!")


print("\n*******Check Account Balance********")

search_Id = int(input("Enter Your Account-No : "))

index = np.where(Account_No == search_Id)[0]

if len(index) > 0:
    i = index[0]

    print("Account Found!")
    print("Account-No :", Account_No[i])
    print("Account-Balance :", Balance[i])
else:
    print("Account Not Found!")


print("\n*******Deposit Money********")

search_Id = int(input("Enter Your Account-No : "))

index = np.where(Account_No == search_Id)[0]

if len(index) > 0:
    i = index[0]

    print("Customer-Name :", customer_name[i])
    print("Account-Balance :", Balance[i])

    deposit = int(input("Enter Your Deposit Amount : "))

    if deposit > 0:
        Balance[i] = Balance[i] + deposit

        print("Money Deposited Successfully!")
        print("Updated Balance :", Balance[i])
    else:
        print("Enter Valid Amount!")

else:
    print("Account Not Found!")


print("\n*******Withdraw Money********")

search_Id = int(input("Enter Your Account-No : "))

index = np.where(Account_No == search_Id)[0]

if len(index) > 0:
    i = index[0]

    print("Customer-Name :", customer_name[i])
    print("Account-Balance :", Balance[i])

    withdraw = int(input("Enter Your Withdraw Amount : "))

    if withdraw > 0 and withdraw <= Balance[i]:
        Balance[i] = Balance[i] - withdraw

        print("Money Withdraw Successfully!")
        print("Updated Balance :", Balance[i])
    else:
        print("Invalid Amount or Insufficient Balance!")

else:
    print("Account Not Found!")


print("\n********Calculate Total Bank Balance*********")

Total = np.sum(Balance)

print("Total Bank Balance :", Total)


print("\n********Calculate Average Balance************")

average = np.mean(Balance)

print("Average Balance :", average)


print("\n**********Find Highest Balance************")

highest = np.max(Balance)
index = np.where(Balance == highest)[0]
i = index[0]
print("Customer-Name :", customer_name[i])
print("Account-No :", Account_No[i])
print("Highest-Balance :", highest)

print("\n********Find Lowest Balance*******")

lowest = np.min(Balance)
index = np.where(Balance == lowest)[0]
i = index[0]
print("Customer-Name :", customer_name[i])
print("Account-No :", Account_No[i])
print("Lowest-Balance :", lowest)

print("\n*******Update Customer Name***********")

search_Id = int(input("Enter Your Account-No : "))
index = np.where(Account_No == search_Id)[0]
if len(index) > 0:
    i = index[0]
    print("Old Customer Name :", customer_name[i])
    update_name = input("Enter Your Update Name : ")
    customer_name[i] = update_name

    print("Customer Name Updated Successfully!")
    print("Account-No :", Account_No[i])
    print("Account-Type :", Account_type[i])
    print("Customer-Name :", customer_name[i])
    print("Account-Balance :", Balance[i])

else:
    print("Account Not Found!")

print("\n*******Customers Above Average Balance*******")

average = np.mean(Balance)

for i in range(len(Balance)):
    if Balance[i] > average:
        print("Customer-Name :", customer_name[i],
              "Balance :", Balance[i])


print("\n*******Customers Below Average Balance*******")

average = np.mean(Balance)

for i in range(len(Balance)):
    if Balance[i] < average:
        print("Customer-Name :", customer_name[i],
              "Balance :", Balance[i])


print("\n*******Sort Customers By Balance*******")

sort_index = np.argsort(Balance)

for i in sort_index:
    print("Account-No :", Account_No[i],
          "Customer-Name :", customer_name[i],
         "Balance :", Balance[i])



print("\n*******Final Bank Customer Records*******")

for i in range(len(customer_name)):
    print(Account_No[i], "\tAccount-Type :", Account_type[i],
          "\tCustomer-Name :", customer_name[i],
          "\tBalance :", Balance[i])

print("\n********Thank You For Using Bank Management System********")