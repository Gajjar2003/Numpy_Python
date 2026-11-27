import numpy as np


# Array Creating

# x = np.array([1,2,3,4,5,6])
# print(x)
# print(type(x))


#  empty list append a list and convert it into array

# l = []
# for i in range(1,5):
#     x = int(input("Enter a number:"))
#     l.append(x)

# print(np.array(l))
# print(type(np.array(l)))


# Type of array

# 1D Array

x = np.array([1,2,3,4,5])
print(x)
print(x.ndim)

# 2D array

x = np.array([[1,2,3],[1,2,3]])
print(x)
print(x.ndim)


# 3D array

x = np.array([[[1,2,3],[4,5,6],[7,8,9]]])
print(x)
print(x.ndim)


# multi-dimensional array

x = np.array([1,2,3,4],ndmin=10)
print(x)
print(x.ndim)


