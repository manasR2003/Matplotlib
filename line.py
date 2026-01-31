import numpy as np
import matplotlib.pyplot as plt

x=np.array([1,2,3,4,5])
y=np.array([10,20,30,40,50])

plt.plot(x,y,ls=':')
plt.show()

plt.plot(x,y,ls='--')
plt.show()

plt.plot(x,y,ls='-.')
plt.show()

plt.plot(x,y,ls='-')
plt.show()

plt.plot(x,y,ls=':',lw=5)
plt.show()

plt.plot(x,y,ls=':',lw=5,c='r')
plt.show()

#creating multiple line in one graph

x1=np.array([2,4,6,8,10])
y1=np.array([5,10,15,20,25])

plt.plot(x,y,c='r')
plt.plot(x1,y1,c='b')

plt.show()