# 12. Create a 1D array containing 10 elements and print its shape.

import numpy as np

x = np.array([1,2,3,4,5,6,7,8,9,10])
print(x.shape)


# 13. Create a 2D array of 3 rows and 4 columns. Print its shape.

x = np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12]])
print(x.shape)


# 14. Create a 3D array and print its shape.

x = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
print(x.shape)


# 15. Create a 2×3 array and print its dimensions using ndim.

x = np.array([[1,2,3],[4,5,6]])
print(x.ndim)


# 16. Create a 4×4 array and print its total elements using size.

x = np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]])
print(x.size)