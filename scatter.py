import numpy as np
import matplotlib.pyplot as plt

x=np.array([1,2,3,4,5,6,7,8,9,10])
y=np.array([10,57,38,27,16,28,47,16,35,47])
sizes=np.array([100,200,300,400,500,400,300,200,100,100])
colors = np.array(["red","green","blue","yellow","pink","black","orange","purple","beige","brown"])

plt.scatter(x,y,marker='*',c=colors,s=sizes)
plt.show()


colors = np.array([10, 20, 30, 40,  50,  60, 70, 80, 90, 100])
plt.scatter(x,y,marker='*',c=colors,cmap='viridis',s=sizes,alpha=0.7)
plt.colorbar()
plt.show()