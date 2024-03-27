import os
import openpyxl


#1. 인스타, 2. 페북, 3. 블로그, 4. 유튜브
def replace_illegal_chars(value):
    """
    Excel에서 허용되지 않는 문자를 대체합니다.
    특히, 대부분의 제어 문자를 제거합니다.
    """
    # Excel에서 문제를 일으킬 수 있는 제어 문자를 제거
    # 줄 바꿈(\n)과 탭(\t)은 유지
    value = ''.join(c for c in value if c >= ' ' or c in '\n\t')
    # 유니코드 범위 초과 문자 대체
    value = ''.join(c if ord(c) <= 0xFFFF else '?' for c in value)
    return value

def style_excel(ws, target):
    for row in ws.iter_rows(min_row=1, max_row=1):
        for cell in row:
            cell.font = openpyxl.styles.Font(bold=True)
            cell.fill = openpyxl.styles.PatternFill(start_color="00FF00", end_color="00FF00", fill_type="solid")
            cell.alignment = openpyxl.styles.Alignment(horizontal="center", vertical="center")
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row):
        for cell in row:
            cell.alignment = openpyxl.styles.Alignment(horizontal="center", vertical="center")
    
    # 하이퍼링크 추가
    if target == 1 or target == 2:
        for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=7, max_col=7):
            for cell in row:
                cell.hyperlink = cell.value
                cell.style = "Hyperlink"
    else:
        for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=7, max_col=7):
            for cell in row:
                cell.hyperlink = cell.value
                cell.style = "Hyperlink"
    
    # 테두리 추가
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
        for cell in row:
            cell.border = openpyxl.styles.Border(left=openpyxl.styles.Side(style='thin'), right=openpyxl.styles.Side(style='thin'), top=openpyxl.styles.Side(style='thin'), bottom=openpyxl.styles.Side(style='thin'))

    # for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=5, max_col=6):
    #     for cell in row:
    #         cell.number_format = '#,##0'
    # 정렬가능한 표로 만들기
    ws.auto_filter.ref = ws.dimensions
    ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    ws.auto_filter.add_sort_condition("A2:A1000")

def save_excel(filename, rtn, target):
    # 이미 파일이 존재하면 False를 반환합니다.
    if os.path.exists(f'{filename}.xlsx'):
        return False

    wb = openpyxl.Workbook()
    sheet = wb.active

    if target == 1:
        sheet.append(["번호", "업로드 날짜", "콘텐츠 유형", "내용", "좋아요수", '댓글수', "URL"])
    elif target == 2:
        sheet.append(["번호", "업로드 날짜", "콘텐츠 유형", "내용", "좋아요수", "댓글수", "URL"])
    elif target == 3:
        sheet.append(["번호", "업로드 날짜", "제목", "내용", "공감수", "댓글수", "URL"])
    elif target == 4:
        sheet.append(["번호", "업로드 날짜", "제목", "내용", "조회수", "댓글수", "URL"])

    # 데이터 추가
    for i in rtn:
        i = [replace_illegal_chars(x) if isinstance(x, str) else x for x in i]
        sheet.append(i)
        
    style_excel(sheet, target)
    wb.save(f'{filename}.xlsx')
    return True
