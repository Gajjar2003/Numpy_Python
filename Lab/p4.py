# 17. Create an array from 1 to 12 and reshape it into 3 rows and 4 columns.

import numpy as np

x = np.arange(1,13)
print(x.reshape(3,4))


# 18. Create an array from 1 to 16 and reshape it into a 4×4 matrix.

x = np.arange(1,17)
print(x.reshape(4,4))

# 19. Create an array from 1 to 20 and reshape it into 5 rows and 4 columns.

x = np.arange(1,21)
print(x.reshape(5,4))

# 20. Create an array from 1 to 24 and reshape it into a 3D array of shape (2, 3, 4).

x = np.arange(1,25)
print(x.reshape(2,3,4))


# 21. Create an array of 12 elements and reshape it into 2 rows and 6 columns.

x = np.arange(1,13)
print(x.reshape(2,6))

# 22. Create a 3×4 array and convert it back into a 1D array using reshape(-1).

x =np.arange(1,13)
print(x.reshape(3,4))