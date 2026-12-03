import numpy as np

# Copy Array in Numpy array  Ye array me original array me change but copy array me change nahi hoga

x = np.array([1,2,3,4,5])
co = x.copy()

x[0] = 10

print(x)
print(co)



# View Array in Numpy array   ye array me original array me change aur view array me bhi change hoga

x = np.array([1,2,3,4,5])
vi = x.view()

x[1] = 20
print(x)
print(vi)


