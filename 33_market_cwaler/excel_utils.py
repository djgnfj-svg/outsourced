
import time
import openpyxl



# 엑셀스타일
def _style_excel(ws):
    # for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=8, max_col=9):
    #     for cell in row:
    #         cell.hyperlink = cell.value
    #         cell.style = "Hyperlink"
    # for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
    #     for cell in row:
    #         cell.border = openpyxl.styles.Border(left=openpyxl.styles.Side(style='thin'), right=openpyxl.styles.Side(style='thin'), top=openpyxl.styles.Side(style='thin'), bottom=openpyxl.styles.Side(style='thin'))
    # ws.auto_filter.ref = ws.dimensions
    # ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    # ws.auto_filter.add_sort_condition("A2:A1000")
    pass

# 엑셀저장
def _save_excel(file_name:str, result:list, tap_name:str, sold_out=False, error=False):
    if sold_out:
        file_name = "품절_" + file_name
    elif error:
        file_name = "에러_" + file_name
    else:
        file_name = "결과_" + file_name
    
    file_root = './결과모음/'
    try:
        wb = openpyxl.load_workbook(file_root + file_name)
    except FileNotFoundError:
        wb = openpyxl.Workbook()

    if tap_name not in wb.sheetnames:
        ws = wb.create_sheet(tap_name)
    else:
        ws = wb[tap_name]

    if sold_out:
        ws.append(['품절여부', '링크'])
    elif error:
        ws.append(['에러여부', '링크'])
    else :
        ws.append(['브랜드', '품번', '가격', '판매처', '링크', '사이즈'])


    for r in result:
        ws.append(r)
    if 'Sheet' in wb.sheetnames:
        wb.remove(wb['Sheet'])
    _style_excel(ws)
    # 만약 Sheet라는 이름의 시트가 있다면
    wb.save(file_root + file_name)
    wb.close()

