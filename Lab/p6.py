# Create two arrays [10, 20, 30] and [5, 10, 15]. Add both arrays.

import numpy as np

x = np.array([10,20,30])
y =np.array([50,60,70])

z =np.add(x,y)
print(z)


# Create two arrays [50, 40, 30] and [10, 20, 5]. Subtract the second array from the first.

x = np.array([50,40,30])
y =np.array([10,20,5])

z = np.subtract(x,y)
print(z)

# Create two arrays [2, 4, 6] and [3, 5, 2]. Multiply both arrays.

x = np.array([2,4,6])
y = np.array([3,5,2])

z = np.multiply(x,y)
print(z)

# Create two arrays [20, 40, 60] and [2, 4, 5]. Divide both arrays.

x =np.array([20,40,60])
y= np.array([2,4,5])

z = np.divide(x,y)
print(z)

# Create an array [10, 20, 30, 40, 50]. Find its total sum.

x = np.array([10,20,30,40,50])
z =np.sum(x)
print(z)

# Create an array [15, 25, 5, 45, 35]. Find minimum and maximum values.

x = np.array([15,25,5,45,35])
print(np.min(x))
print(np.max(x))
