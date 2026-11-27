# createing to Shape array of Numpy
import numpy as np

x = np.array([1,2,3,4,5,6],ndmin=2)
print(x)
print(x.ndim)
print(x.shape)


# createing to reshape array of Numpy

y = np.array([1,2,3,4,5,6])
x = y.reshape(2,3)

print(x)
print(x.ndim)


# convert array into 1-D array

y = np.array([[1,2,3],[4,5,6]])
x = y.reshape(-1)

print(y)
print(y.ndim)
print(x)
print(x.ndim)

