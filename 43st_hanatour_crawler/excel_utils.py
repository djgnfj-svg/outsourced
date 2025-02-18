import time
import openpyxl

from utils import message_box

def _save_excel(result, file_root='./',file_name='result', tap_name=None, date=True):
    if date:
        file_name = time.strftime("%Y%m%d_%H%M") + "_" + file_name
    if ".txt" not in file_name:
        file_name += '.txt'

    try:
        with open(file_root + file_name, 'w', encoding='utf-8') as file:
            file.write('태그\t제목\t링크\t후기\t태그\t나이\n')
            for r in result:
                file.write('\t'.join(map(str, r)) + '\n')
    except Exception as e:
        print(f"Error saving the file: {e}")

    message_box("알림", "텍스트 파일 저장이 완료 되었습니다.")