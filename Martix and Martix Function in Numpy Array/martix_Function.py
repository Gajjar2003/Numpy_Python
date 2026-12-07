import numpy as np

x = np.matrix([[1,2,3],[4,5,6]])
print(x)
print(type(x))

x = np.matrix([[1,2],[4,5]])
y = np.matrix([[1,2],[4,5]])
print(x)
print(type(x))
print(np.multiply(x,y))




x = np.matrix([[1,2,3],[4,5,6]])

print(np.transpose(x))


x = np.matrix([[1,2,3],[4,5,6]])

print(np.swapaxes(x, 0, 1))


x = np.matrix([[1,2],[3,4]])

print(np.linalg.inv(x))

x = np.matrix([[1,2],[3,4]])

print(np.linalg.matrix_power(x, 2))

x = np.matrix([[1,2], [3,4]])

print(np.linalg.det(x))