import numpy as np

# Create an array [10,20,30,40,50]. Find the index of value 30 using np.where().

x =np.array([10,20,30,40,50,60])
z = np.where(x == 30)
print(z)

# Create an array [5,10,15,20,25,30]. Find all values greater than 15.

x = np.array([5,10,15,20,25,30])
z =np.where(x > 15)
print(z)

# Create an array [10,20,30,40,50,60]. Find the indexes of all even numbers.

x = np.array([10,20,30,40,50,60])
z =np.where(x %2==0 )
print(z)

# Create an array [1,2,3,4,5,6,7,8]. Find the indexes of values greater than 5.

x = np.array([1,2,3,4,5,6,7,8])
z =np.where(x > 5)
print(z)

#Create an array [10,20,30,40,50]. Find the index of value 35 using np.searchsorted().

x = np.array([10,20,30,40,50])
z =np.searchsorted(x,35)
print(z)