import numpy as np

a = np.array([[13, 14, 5],  #0
              [8, 37, 84],  #1
              [98, 7, 3],  #2
              [5, 6, 90]])  #3
c = np.array([1, 0, 2])


print(a[range(3), c])
print(a[1:3,c])
print(a[0:4,c])