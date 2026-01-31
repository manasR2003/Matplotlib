import numpy as np
import matplotlib.pyplot as plt

x=np.array([1,2,3,4,5])
y=np.array([10,20,30,40,50])

plt.plot(x,y)
plt.grid()#this is for x and y axis both
plt.show()

plt.plot(x,y)
plt.grid(axis='x',ls=':')#this is for x axis
plt.show()

plt.plot(x,y)
plt.grid(axis='y',c='r')#this is for y axis 
plt.show()