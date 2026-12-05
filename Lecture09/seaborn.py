import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_excel('./dataFile/05_data1.xlsx')

# data가 이미 로드되어 있다고 가정
# 필요한 6개 열만 복사해서 원본은 그대로 두기
cols = ['gender', 'height', 'weight', 'waist', 'drinking', 'smoking']
data6 = data.loc[:, cols].copy()

# 숫자 열에 문자 라벨을 넣을 수 있도록 자료형 변경
label_cols = ['gender', 'drinking', 'smoking']
data6 = data6.astype({col: 'object' for col in label_cols})

# 성별
data6.loc[data6['gender'] == 1, 'gender'] = 'M'
data6.loc[data6['gender'] == 2, 'gender'] = 'F'

# 음주 여부
data6.loc[data6['drinking'] == 0, 'drinking'] = 'Non-drinking'
data6.loc[data6['drinking'] == 1, 'drinking'] = 'Drinking'

# 흡연 상태
data6.loc[data6['smoking'] == 1, 'smoking'] = 'Non-smoking'
data6.loc[data6['smoking'] == 2, 'smoking'] = 'Quit-smoking'
data6.loc[data6['smoking'] == 3, 'smoking'] = 'Smoking'

# .py 파일에서도 처음 5행이 출력되도록 print 사용
print(data6.head())