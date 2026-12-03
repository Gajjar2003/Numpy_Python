import numpy as np 

# minimum,maximum,argmin,argmax,sqrt,sin,cos,cumsum,axis


x = np.array([[2,3,1],[4,5,6]])

print("min",np.min(x),np.argmin(x))
print("max",np.max(x),np.argmax(x))
print("sqrt",np.sqrt(x))
print("sin",np.sin(x))
print("cos",np.cos(x))
print("cumsum",np.cumsum(x))
print("axis 0",np.max(x,axis=1))