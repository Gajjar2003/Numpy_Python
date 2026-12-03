import numpy as np


# 1D array iteration

# x = np.array([1,2,3,4,5,6,7,8,9,10])

# for i in x:
#     print(i)


# 2D array iteration

# x = np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(x)
# print(x.ndim)

# for i in x:
#   for j in i:
#     print(j)


# 3D array iteration

# x = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])

# for a in x:
#     for b in a:
#         for c in b:
#             print(c)



# **********************************


# Itrating using function nditer()

# x = np.array([[1,2,3],[4,5,6],[7,8,9]])

# for i in np.nditer(x):
#     print(i)



# ****************************************


# Itearting using ndenumerate() 2D array check the index of the element 

# x = np.array([[1,2,3],[4,5,6],[7,8,9]])

# for i,d in np.ndenumerate(x):
#     print(x,d)


# Iterating using ndenumerate() 3D array check the index of the element

# x = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])

# for i,d in np.ndenumerate(x):
#     print(i,d)