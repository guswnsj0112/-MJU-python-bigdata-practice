import matplotlib.pyplot as plt
plt.title('X, Y range properties')
xdata = [15, 25, 35, 45]
ydata = [2, 4, 6, 8]
plt.plot(xdata,ydata, color = 'b', linestyle='--', marker='^', markersize='7')
plt.xlim(10,50)
plt.ylim(0,10)
plt.show()