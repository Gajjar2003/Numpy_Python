# 7. Create an array of integers and print its data type.

import numpy as np

x =np.array([1,2,3,4,5,6])
print(x)
print(x.dtype)


# 8. Create an array of floating-point numbers and print its data type.

x = np.array([1.1, 2.2, 3.3, 4.4, 5.5])
print(x)
print(x.dtype)


# 9. Create an integer array and convert it into float using astype().

x = np.array([1,2,3,4,5])

y = x.astype(float)

print(x)
print(x.dtype)

print(y)
print(y.dtype)


# 10. Create a float array and convert it into integer.

x = np.array([1.1, 2.2, 3.3, 4.4, 5.5])

print(x)
print(x.dtype)

y = x.astype(int)
print(y)
print(y.dtype)


# 11. Create an array using dtype='int32' and print its data type.

x = np.array([1,2,3,4,5],dtype="int64")
print(x)
print(x.dtype)

