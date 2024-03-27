import openpyxl
import os

# 새로운 워크북 생성
regions = ["서울","부산","대구","인천","광주","대전","울산","세종","경기","강원","충북","충남","전북","전남","경북","경남","제주"]

for region in regions:
    new_wb = openpyxl.Workbook()
    new_ws = new_wb.active
    new_ws.append(['상호', '대표자', '주소', '업종', '전화번호'])
    # 각 지역의 파일 목록을 가져옴
    try :
        files = [f for f in os.listdir(region) if f.startswith(region+'_') and f.endswith('.xlsx')]
    except FileNotFoundError:
        print(f"{region} 폴더가 존재하지 않습니다.")
        continue
    # 각 파일에서 데이터를 읽어들이고, 모든 데이터를 하나의 워크시트에 합침
    for file in files:
        wb = openpyxl.load_workbook(os.path.join(region, file))  # Here's the change
        ws = wb.active

        # 2열부터의 값들만 선택
        for row in ws.iter_rows(min_row=2, values_only=True):
            new_ws.append(row)
        
    # 결과를 새 엑셀 파일에 저장
    new_wb.save(f'{region}_결과.xlsx')
    new_wb.close()
