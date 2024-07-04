import time
import openpyxl

from utils import message_box

def get_urls_keywords():
    urls = []
    keywords = []
    wb = openpyxl.load_workbook('urls.xlsx')
    ws = wb.active
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=2):
        for cell in row:
            if cell.column == 2:
                urls.append(cell.value)
            else:
                keywords.append(cell.value)
    wb.close()
    return urls, keywords


def _style_excel(ws):
    # for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=2, max_col=3):
    #     for cell in row:
    #         cell.hyperlink = cell.value
    #         cell.style = "Hyperlink"
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
        for cell in row:
            cell.border = openpyxl.styles.Border(left=openpyxl.styles.Side(style='thin'), right=openpyxl.styles.Side(style='thin'), top=openpyxl.styles.Side(style='thin'), bottom=openpyxl.styles.Side(style='thin'))
    ws.auto_filter.ref = ws.dimensions
    ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    ws.auto_filter.add_sort_condition("A2:A1000")

def _save_excel(result, file_root='./',file_name='result', tap_name='결과', date=True):
    if date:
        file_name = time.strftime("%Y%m%d_%H%M") + "_" + file_name
    if ".xlsx" not in file_name:
        file_name += '.xlsx'

    try:
        wb = openpyxl.load_workbook(file_root + file_name)
    except FileNotFoundError:
        wb = openpyxl.Workbook()

    if tap_name not in wb.sheetnames:
        ws = wb.create_sheet(tap_name)
        if 'Sheet' in wb.sheetnames:
            wb.remove(wb['Sheet'])
    else:
        ws = wb[tap_name]

    ws.append(['상품명', '별점', '등록일', '옵션', '평가', '평가내용'])
    try : 
        for r in result:
            ws.append(r)
    except Exception as e:
        print("여기2?")
        print(e)
    wb.save(f'{file_root + file_name}')
    wb.close()