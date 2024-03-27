import openpyxl

def _style_excel(ws):
    # for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=2, max_col=3):
    #     for cell in row:
    #         cell.hyperlink = cell.value
    #         cell.style = "Hyperlink"
    # for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
    #     for cell in row:
    #         cell.border = openpyxl.styles.Border(left=openpyxl.styles.Side(style='thin'), right=openpyxl.styles.Side(style='thin'), top=openpyxl.styles.Side(style='thin'), bottom=openpyxl.styles.Side(style='thin'))
    # ws.auto_filter.ref = ws.dimensions
    # ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    # ws.auto_filter.add_sort_condition("A2:A1000")
    
    # 4, 5, 7, 8, 10, 11, 14 숫자열에 콤마 추가
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=4, max_col=14):
        for cell in row:
            if cell.value is not None:
                cell.number_format = '#,##0'

def _save_excel(lotte_result, wemakeprice_result, gmarket_result, auction_result):
    wb = openpyxl.load_workbook('result.xlsx')
    ws = wb.active
    for i, r in enumerate(lotte_result, start=2):
        ws.cell(row=i, column=4, value=r[0])
        ws.cell(row=i, column=5, value=r[1])
    for i, r in enumerate(wemakeprice_result, start=2):
        ws.cell(row=i, column=7, value=r[0])
        ws.cell(row=i, column=8, value=r[1])
    for i, r in enumerate(gmarket_result, start=2):
        ws.cell(row=i, column=10, value=r[0])
        ws.cell(row=i, column=11, value=r[1])
    for i, r in enumerate(auction_result, start=2):
        ws.cell(row=i, column=13, value=r[0])
        ws.cell(row=i, column=14, value=r[1])

    _style_excel(ws)
    wb.save('result.xlsx')
    wb.close()
