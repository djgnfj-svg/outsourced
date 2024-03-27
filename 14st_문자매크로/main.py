import pyautogui
import pyperclip
import openpyxl
import time
import threading
import keyboard

# 중단 신호를 저장하는 전역 변수
stop_program = False

def check_for_stop():
    global stop_program
    while True:
        if keyboard.is_pressed('ctrl+q'):# 'q' 키가 눌리면
            stop_program = True  # 중단 신호를 True로 설정
            break

# 키보드 이벤트를 감지하는 스레드를 시작
stop_thread = threading.Thread(target=check_for_stop)
stop_thread.start()

file = openpyxl.load_workbook('message.xlsx')

sheet = file.active
for row in sheet.iter_rows(min_row=2, max_row=sheet.max_row, min_col=1, max_col=3):
    if stop_program:
        break
    img = pyautogui.locateCenterOnScreen('new_message.png')
    if img:
        pyautogui.click(img)
        pyperclip.copy(row[1].value) 
        pyautogui.hotkey("ctrl", "v")
        pyautogui.press('enter')
        if stop_program:
            break

        write_img = pyautogui.locateCenterOnScreen('write_message.png')
        if write_img:
            if stop_program:
                break
            # 있는 메시지 지우기
            pyautogui.click(write_img)
            pyautogui.hotkey("ctrl", "a")
            pyautogui.press('backspace')
            if stop_program:
                break

            pyperclip.copy(row[2].value) 
            pyautogui.click(write_img)
            pyautogui.hotkey("ctrl", "v")
            time.sleep(0.5)
            if stop_program:
                break
            pyautogui.press('enter')