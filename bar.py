import numpy as np
import matplotlib.pyplot as plt

x=np.array(['A','B','C'])
y=np.array([10,20,30])

plt.bar(x,y,width=0.1,color='red')
plt.show()

plt.barh(x,y,height=0.09,color='black')
plt.show()