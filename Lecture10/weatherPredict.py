import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression

seoul = pd.read_excel('./dataFile/(2010-2020) weather.xlsx')
print(seoul.head())


seoul.drop('지점', axis=1, inplace=True)
print(seoul.head())
seoul.columns=['날짜', '평균기온', '최저기온', '최고기온']
print(seoul.head())

#열마다 비어 있는 값(NaN 등)이 몇 개인지 세어
seoul.isnull().sum()
# 최고기온 열만 검사해서, 값이 비어 있으면 그 행 전체를 삭제해.
seoul.dropna(subset=['최고기온'],axis=0, inplace=True)
seoul.isnull().sum()

seoul['년도']=seoul['날짜'].dt.year
print(seoul.head())

# 5단계 데이터 필터링
conditions = (seoul['날짜'].dt.month==8) & (seoul['날짜'].dt.day==15)
seoul0815 = seoul[conditions]
print(seoul0815)

# 데이터 사전 확인
fig = plt.figure(figsize=(15,7))
X = seoul0815['년도']
Y = seoul0815['평균기온']
plt.xlabel('년도')
plt.ylabel('평균기온')
plt.scatter(X,Y)


model = LinearRegression()

# 단순 선형 회귀
X = seoul0815[['년도']]
Y = seoul0815[['평균기온']]

model.fit(X,Y)

result = model.predict(pd.DataFrame({'년도': [2022]}))
print('예측온도:',result)

fig = plt.figure(figsize=(15,7))
sns.regplot(x='년도', y='평균기온', data=seoul0815)
plt.grid()
plt.show()
