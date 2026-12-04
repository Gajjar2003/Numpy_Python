import numpy as np

# Create an array [40,10,50,20,30] and sort it in ascending order.

x = np.array([40,10,50,20,30])
z = np.sort(x)
print(z)

# Create an array [5,2,8,1,9,3] and sort it in descending order.

x =np.array([5,2,8,1,9,3])
z =np.sort(x,descending=True)
print(z)

# Create a 2D array [[3,1,2],[6,4,5]] and sort each row.

x = np.array([[3,1,2],[6,4,5]])
z = np.sort(x)
print(z)


# Create an array [50,20,40,10,30] and find its sorted indexes using np.argsort().

x = np.array([50,20,40,10,30])
z =np.argsort(x)
print(z)

# Create an array [80,30,60,10,50] and print the original array and sorted array.

x = np.array([80,30,60,10,50])
z = np.sort(x)
print(z)

# Create a 2D array [[9,3,6],[7,1,5]] and sort it along axis=0.

x = np.array([[9,3,6],[7,1,5]])
z = np.sort(x,axis=0)
print(z)

