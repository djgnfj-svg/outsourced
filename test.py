import os
import re

# 현재 디렉토리의 폴더 목록을 가져옵니다.
for folder_name in os.listdir('.'):
    # 폴더인지 확인합니다.
    if os.path.isdir(folder_name):
        # 폴더 이름이 **_name 형식에 맞는지 검사합니다.
        match = re.match(r'(\d)st_([a-z\uAC00-\uD7A3]+)_([a-z\uAC00-\uD7A3]+)$', folder_name)
        if match:
            # 폴더 이름을 **st_name 형식으로 변경합니다.
            new_folder_name = f"0{match.group(1)}st_{match.group(2)}_{match.group(3)}"
            os.rename(folder_name, new_folder_name)
            print(f"Renamed '{folder_name}' to '{new_folder_name}'")