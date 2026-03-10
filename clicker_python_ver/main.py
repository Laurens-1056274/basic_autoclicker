import pyautogui
import keyboard
START = '='
STOP = '`'
print("code started running ^w^")
print(f"press {START} to start the clicker, and {STOP} top stop it :3")
while True:
    try:
        if keyboard.is_pressed(START):
            x = True
            while x == True:
                pyautogui.click()
                try:
                    if keyboard.is_pressed(STOP):
                        x = False
                except:
                    break
    except:
        pass