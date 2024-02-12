

import openpyxl

#1. 인스타, 2. 페북, 3. 블로그, 4. 유튜브
def save_excel(filename, rtn, target):
    wb = openpyxl.Workbook()
    sheet = wb.active

    if target == 1:
        sheet.append(["번호", "업로드 날짜", "콘텐츠 유형", "내용", "좋아요수", "URL"])
    elif target == 2:
        sheet.append(["번호", "업로드 날짜", "콘텐츠 유형", "내용", "좋아요수", "댓글수", "URL"])
    elif target == 3:
        sheet.append(["번호", "업로드 날짜", "제목", "내용", "공감수", "댓글수", "URL"])
    elif target == 4:
        sheet.append(["번호", "업로드 날짜", "제목", "내용", "조회수", "댓글수", "URL"])

    for i in rtn:
        sheet.append(i)

    wb.save(f'{filename}.xlsx')