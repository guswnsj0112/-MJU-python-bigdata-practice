import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

x = [[2], [4], [6], [8], [10]]
y = [[81], [93], [90], [97], [100]]
plt.scatter(x,y)
plt.show()

model = LinearRegression()

model.fit(x,y)

result = model.predict([[7]])
print(f'예상점수:{result}')