import numpy as np

# Create an array [10, 20, 30, 40, 50]. Print the first element.

x = np.array([10,20,30,40,50])
print(x[0])

# Create an array [10, 20, 30, 40, 50]. Print the last element.

x =np.array([10,20,30,40,50])
print(x[-1])

# Create an array [10, 20, 30, 40, 50, 60]. Print elements from index 1 to 4.

x = np.array([10,20,30,40,50,60])
print(x[1:5])

# Create an array [5, 10, 15, 20, 25, 30]. Print the first three elements.

x = np.array([5,10,15,20,25,30])
print(x[:3])

# Create a 2D array [[1,2,3],[4,5,6],[7,8,9]]. Print the second row.

x = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(x[1])

# 7. Create a 2D array [[10,20,30],[40,50,60],[70,80,90]]. Print 50 and 60.

x = np.array([[10,20,30],[40,50,60],[70,80,90]])
print(x[1,1:3])