import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_excel('./dataFile/04_data1.xlsx', index_col='area')

for year in range (2015, 2021):
    year = str(year)+'_good'
    chartdata = data[year]
    plt.plot(chartdata, marker='o', label=year)

plt.xlabel('Area')
plt.ylabel('Micrometer')
plt.title('2015~2020 Fine Dust(pm10) Good Line Graph')
plt.legend()
plt.grid()
plt.show()
