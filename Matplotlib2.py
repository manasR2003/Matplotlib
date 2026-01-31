#we can do by using plot(), in this function we are passing x axis and y axis value.
#Draw a line in a diagram from position (1, 3) to position (8, 10)
import matplotlib.pyplot as plt
import numpy as np
x=np.array([1,8])
y=np.array([3,10])

plt.plot(x,y)
plt.show()


#Plotting Without Line
x1=np.array([1,8])
y1=np.array([3,10])

plt.plot(x1,y1,'o')
plt.show()

plt.plot(x1,y1,'*')
plt.show()

#plotting multiple points

x2=np.array([1,2,3,4,5,6])
y2=np.array([10,20,30,40,50,60])

plt.plot(x2,y2,'o')
plt.show()


#plotting graph by using only one axis
x3=np.array([10,20,30,40,50])

plt.plot(x3)
plt.show()

#automatically it takes another axis values.