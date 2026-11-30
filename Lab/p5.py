# 23. Generate 5 random decimal numbers using np.random.rand().

import numpy as np
import random

x = np.random.rand(5)
print(x)

# 24. Generate 10 random integers between 1 and 100 using np.random.randint().

x = np.random.randint(1,101,10)
print(x)


# 25. Generate a 3×3 matrix containing random integers between 1 and 50.

x = np.random.randint(1,51,(3,3))
print(x)

# 26. Generate 5 random numbers using np.random.random().

x = np.random.random(5)
print(x)


# 27. Generate a 4×4 matrix of random decimal numbers.

x = np.random.rand(4,4)
print(x)


# 28. Generate 10 random integers and reshape them into 2 rows and 5 columns.

x = np.random.randint(1,101,10)
print(x.reshape(2,5))

# 29. Generate 20 random integers between 10 and 100 and print their shape.

x = np.random.randint(10,101,20)
print(x)


# 30. Generate 5 random numbers using np.random.seed(10) and print them.

x = np.random.seed(10)
print(np.random.rand(5))