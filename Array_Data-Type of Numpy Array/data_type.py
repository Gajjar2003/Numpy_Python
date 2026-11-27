#  Array Checking to data type of Numpy Array
import numpy as np

# 1.int64

a = np.array([1,2,3,4,5,6])
print(a.dtype)
print(a)

# 2.float64

b = np.array([1.5,2.5,3.5,4.5,5.5])
print(b.dtype)
print(b)

# 3.String

c = np.array(['a','b','c','d','e'])
print(c.dtype)
print(c)

# 4.boolean

d = np.array([True,False,True,False])
print(d.dtype)
print(d)  


# 5.complex

e = np.array([1+2j, 3+4j, 5+6j])
print(e.dtype)
print(e)


# *****************************************************************

# Data-type conversion of Numpy Array

a = np.array([1,2,3,4,5,6])
b  = np.float64(a)
c = np.int_(b)

print(a.dtype)
print(b.dtype)
print(c.dtype)

print(a)
print(b)
print(c)

