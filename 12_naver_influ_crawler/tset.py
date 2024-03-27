import pandas as pd

# 엑셀 파일 읽기
df = pd.read_excel('result.xlsx')

# 2번째 열에 중복 값이 있는지 확인
duplicates = df[df.iloc[:, 1].duplicated()]

print(duplicates)