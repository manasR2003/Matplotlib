import numpy as np
import matplotlib.pyplot as plt

x1=np.array([1,2,3,4,5])
y1=np.array([10,20,22,21,50])

plt.subplot(2,2,1)
plt.plot(x1,y1,ls=':',c='r')
plt.xlabel('x axis')
plt.ylabel('y axis')
plt.title('First')

x2=np.array([1,2,3,4,5])
y2=np.array([10,20,22,21,50])

plt.subplot(2,2,2)
plt.plot(x2,y2,ls=':',c='b')
plt.xlabel('x axis')
plt.ylabel('y axis')
plt.title('second')

x3=np.array([1,2,3,4,5])
y3=np.array([10,20,22,21,50])

plt.subplot(2,2,3)
plt.plot(x3,y3,ls=':',c='b')
plt.xlabel('x axis')
plt.ylabel('y axis')
plt.title('third')

x4=np.array([1,2,3,4,5])
y4=np.array([10,20,22,21,50])

plt.subplot(2,2,4)
plt.plot(x4,y4,ls=':',c='hotpink')
plt.xlabel('x axis')
plt.ylabel('y axis')
plt.title('Fourth')

plt.suptitle('Subplot')
plt.show()




