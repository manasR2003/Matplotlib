
# different marker style
import numpy as np
import matplotlib.pyplot as plt

x=np.array([1,2,3,4,5])
y=np.array([10,20,30,40,50])

# plt.plot(x,y,marker='*')
# plt.plot(x,y,marker='o')
plt.plot(x,y,marker='+')
plt.show()

# there is format called marker|linestyle|color

plt.plot(x,y,'*-.r')
plt.show()

#we have also marker size , marker face color and marker edge color
plt.plot(x,y,marker='o',ms=20,mfc='b',mec='r',ls='--',c='r')
plt.show()
