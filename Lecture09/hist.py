import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv('./dataFile/04_data2.csv')

setosa = data.loc[data.Species=='setosa', ['Species', 'PetalLength']]
plt.hist(setosa['PetalLength'], bins=8, label='Petal Length')

plt.xlabel('Petal')
plt.ylabel('Length')
plt.title('Iris Setosa Petal Histogram')
plt.legend()
plt.grid()
plt.show()