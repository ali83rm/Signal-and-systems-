import matplotlib.pyplot as plt
import numpy as np
x=[-2 , -1 , 0 , 1, 2]
y=[-1 , -1 , 0 , 1, 1]
x1=[]
for i in x:
    j=i+2
    x1=x1+[j]
print(x1)
plt.scatter(x1,y)
plt.xlabel('n')
plt.ylabel('x[n]')
plt.grid(axis='both')
plt.show()
