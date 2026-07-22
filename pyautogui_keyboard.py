import pyautogui
import time

# keyboard operations
pyautogui.typewrite(" #  # Hello, World!", interval=0.11)  # Type the text "Hello, World!" with a 0.25 second interval between each character

#hotkeys
pyautogui.hotkey('ctrl', 'c')  # Press the Ctrl+C hotkey 

pyautogui.press('enter')  # Press the Enter key

pyautogui.keyDown('shift')  # Hold down the Shift key
pyautogui.typewrite('bismillah')  # Press the F key
pyautogui.keyUp('tab')  # Release the Shift key
pyautogui.press('enter')  # Press the Enter key #  # Hello, World!
