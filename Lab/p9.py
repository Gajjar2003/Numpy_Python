import numpy as np

# Join two arrays [1,2,3] and [4,5,6] using concatenate().

x = np.array([1,2,3])
y = np.array([4,5,6])

z = np.concatenate((x,y))
print(z)


# Join two 2D arrays using concatenate() with axis=0.

x = np.array([[1,2,3]])
y = np.array([[4,5,6]])

z =np.concatenate((x,y),axis=0)
print(z)

# Join two 2D arrays using concatenate() with axis=1.

x = np.array([[11,12,13]])
y = np.array([[14,15,16]])

z =np.concatenate((x,y),axis=1)
print(z)


# Join two arrays using np.hstack().

x = np.array([[11,12,13]])
y = np.array([[14,15,16]])

z = np.hstack((x,y))
print(z)


# Create an array [10,20,30,40,50,60] and split it into 3 parts

x = np.array([10,20,30,40,50,60])
z = np.split(x,3)
print(z)

# 18. Create an array [1,2,3,4,5,6,7,8] and split it into 4 parts using array_split().

x = np.array([1,2,3,4,5,6,7,8])
z =np.array_split(x,4)
print(z)