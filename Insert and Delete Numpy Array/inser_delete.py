import numpy as np

x = np.array([1,2,3,4,5,6])
z = np.insert(x,2,7)
print(z)

x = np.array([[1,2,3],[4,5,6]])
print(x.ndim)
z = np.insert(x,1,10,axis=1)
print(z)

x = np.array([1,2,3,4,5,6])
z = np.append(x,7)
print(z)


x = np.array([[1,2,3],[4,5,6]]) 
z = np.append(x,[[7,8,9]],axis=0)
print(z)

x = np.array([11,23,14,15,16])
z = np.delete(x,1)
print(z)