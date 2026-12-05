import pandas as pd
filename = './music.csv'
df = pd.read_csv(filename)
df.drop(['agency', 'type'], axis=1, inplace= True)
print(df.columns)
df.columns = ['제목', '이름', '인원수', '구분', '발매일', '장르']
print(df.head())


df['발매일'] = pd.to_datetime(df['발매일'])
df['년도'] = df['발매일'].dt.year
df['월'] = df['발매일'].dt.month 
df['일'] = df['발매일'].dt.day 

print(df.head())

nd = df.groupby('장르').count()
print(nd)