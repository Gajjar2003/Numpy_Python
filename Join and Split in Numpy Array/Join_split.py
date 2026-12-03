import numpy as np 

#  join array uring concatenate() function

# x = np.array([1,2,3,4])
# y = np.array([5,6,7,8])

# z = np.concatenate((x,y))
# print(z)


# join array using stack() function

# x = np.array([1,2,3,4])
# y = np.array([5,6,7,8])

# z = np.stack((x,y), axis=1)
# z1 = np.hstack((x,y))
# z2 = np.vstack((x,y))
# z3 = np.dstack((x,y))
# print(z)
# print(z1)
# print(z2)
# print(z3)



# 2D array joing array using concatenate() function


# x = np.array([[1,2],[3,4]])
# y = np.array([[5,6],[7,8]])


# z = np.concatenate((x,y),axis=None)
# print(z)



# ***********************************************************************

# Split array using split() function


# x = np.array([1,2,3,4,5,6,7,8])
# si =np.array_split(x,3)
# print(si)


# 2D array split using split() function

# x = np.array([[1,2,3,4],[5,6,7,8]])
# si = np.array_split(x,2,axis=1)
# print(si)