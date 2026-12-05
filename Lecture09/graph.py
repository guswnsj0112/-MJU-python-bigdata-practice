import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv('./dataFile/04_data2.csv')
PetalLength = data['PetalLength']
PetalWidth = data['PetalWidth']
SepalLength = data['SepalLength']
SepalWidth = data['SepalWidth']
plt.figure(figsize=(10,4))
plt.scatter(PetalLength, PetalLength, color='r', edgecolors='w', label='PetalLength * PetalWidth')
plt.scatter(SepalLength, SepalWidth, color='b', edgecolors='w', label='SepalLength * SepalWidth')
plt.xlabel('Length')
plt.ylabel('Width')
plt.title('Iris Petal Group Scatter Graph')
plt.legend()
plt.grid()
plt.show()