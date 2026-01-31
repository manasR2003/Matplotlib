#Matplotlib is library in python.
#Matplotlib is used for graphical representation.
#It is also known as low level graph plotting library.

#we can install by pip install matplotlib

import matplotlib
print(matplotlib.__version__) #it is used for checking the version of matplotlib.

#Draw a line in a diagram from position (0,0) to position (6,250):
import matplotlib.pyplot as plt
import numpy as np

x=np.array([0,6])
y=np.array([0,250])

plt.plot(x,y)
plt.show()


