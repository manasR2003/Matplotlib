import numpy as np
import matplotlib.pyplot as plt

x=np.array([10,30,20,20,20])
labesl=['apple','mango','banana','carrot','onion']

plt.pie(x,startangle=90,explode=[0.1,0.0,0.2,0.0,0.3],shadow=True,labels=labesl)
plt.legend(title='furits')
plt.show()