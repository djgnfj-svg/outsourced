
import time
import openpyxl



# 엑셀스타일
def _style_excel(ws):
    # for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=8, max_col=9):
    #     for cell in row:
    #         cell.hyperlink = cell.value
    #         cell.style = "Hyperlink"
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
        for cell in row:
            cell.border = openpyxl.styles.Border(left=openpyxl.styles.Side(style='thin'), right=openpyxl.styles.Side(style='thin'), top=openpyxl.styles.Side(style='thin'), bottom=openpyxl.styles.Side(style='thin'))
    ws.auto_filter.ref = ws.dimensions
    ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    ws.auto_filter.add_sort_condition("A2:A1000")

# 엑셀저장
def _save_excel(result):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(['이름1', '이름2'])
    for r in result:
        ws.append(r)

    _style_excel(ws)
    wb.save(f'result_{time.strftime("%Y%m%d_%H%M%S")}.xlsx')

