import openpyxl

wb2 = openpyxl.Workbook()
ws2 = wb2.active
ws2.append(['기업명', '분류', '기업 정보', '부스 위치', 'URL'])

for i in range(0, 42):
    #파일 읽어오기
    wb = openpyxl.load_workbook(f'reseult{i}.xlsx')
    ws = wb.active
    #파일 1행 빼고 읽어오기
    rows = ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=5)
    #다른 파일에 붙여넣기
    for row in rows:
        row_values = [cell.value for cell in row]
        ws2.append(row_values)
        if row_values[4] is not None: 
                cell = ws2.cell(row=ws2.max_row, column=5)
                cell.hyperlink = row_values[4]
                cell.style = "Hyperlink"
    wb.close()
    print(f'{i}번째 파일 완료')

# 모든 파일을 읽은 후에 저장
wb2.save('temp.xlsx')
wb2.close()