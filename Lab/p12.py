import numpy as np
#  Create two arrays and perform addition, subtraction, multiplication and division.

x = np.array([1,2,3,4])
y = np.array([5,6,7,8])

z = np.add(x,y)
z1 = np.subtract(x,y)
z2 = np.multiply(x,y)
z3 = np.divide(x,y)

print(z,z1,z2,z3)


#  Create a 2D array and print its first row and last column.

x = np.array([[1,2,3,4],[5,6,7,8]])
print(x)
print(x[0,:])
print(x[:,-1])

# Create an array of 20 random integers. Sort it and print the maximum value.

x = np.random.randint(1,21,20)
print(x)

y = np.sort(x)
print(y)

z = np.max(y)
print(z)

# Create two arrays, join them and split the resulting array into 2 parts.

x = np.array([1,2,3,4])
y = np.array([5,6,7,8])

z = np.concatenate((x,y))
print(z)

a = np.split(z,2)
print(a)


#  Create an array from 1 to 20. Find all even numbers and sort them in descending order.

x = np.arange(1,21)
print(x)

y = x[x %2==0]
print(y)

z = np.sort(y,descending=True)
print(z)

# Create a 3×3 array. Iterate through all elements and calculate their total sum.

x = np.array([[[1,2,3],[4,5,6],[7,8,9]]])
print(x)
z = np.sum(x)
print(z)

