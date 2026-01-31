import numpy as np
import matplotlib.pyplot as plt

x=np.array([1,2,3,4,5])
y=np.array([10,20,22,21,50])

plt.plot(x,y)
plt.xlabel('people',color='r',size=20)
plt.ylabel('age',color='b',size=20)
plt.title('Graph',color='hotpink',size=15,loc='right')

plt.show()