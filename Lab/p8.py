import numpy as np

# Create an array [10, 20, 30, 40, 50] and print each element using a for loop.

x = np.array([10,20,30,40,50,60])

for i in x:
  print(i)


# Create a 2D array [[1,2,3],[4,5,6]] and print each element using a for loop.

x = np.array([[1,2,3],[4,5,6]])

for i in x :
  for j in i:
    print(j)


# Create a 2D array [[10,20],[30,40]] and iterate using np.nditer().

x = np.array([[10,20],[30,40]])

for i in np.nditer(x):
  print(i)

# Create an array [5, 10, 15, 20] and print each element with its index using np.ndenumerate().

x = np.array([5,10,15,20])
for i in np.ndenumerate(x):
  print(i)

#  Create a 3D array and print all elements using np.nditer().

x=np.array([[[1,2,3]]])
print(x)
print(x.ndim)

for i in np.nditer(x):
  print(i)