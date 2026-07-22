import pyautogui
import time

pyautogui.hotkey('win', 'r')
time.sleep(1)

pyautogui.write('chrome')
pyautogui.press('enter')

time.sleep(3)

# Select first profile
pyautogui.press('tab')
time.sleep(0.5)
pyautogui.press('enter')

time.sleep(5)
# here new tab
pyautogui.hotkey('ctrl', 't')
# Now the browser window is open
pyautogui.hotkey('ctrl', 'l')
pyautogui.write("https://www.w3schools.com/", interval=0.1)
pyautogui.press('enter')


# copy full data in website
pyautogui.hotkey('ctrl', 'a')
pyautogui.hotkey('ctrl', 'c')   

# open notepad and paste the data
pyautogui.hotkey('win', 'r')
time.sleep(1)       
pyautogui.write('notepad')
pyautogui.press('enter')
pyautogui.hotkey('ctrl', 'n')  # Create a new file in Notepad
time.sleep(2)
pyautogui.hotkey('ctrl', 'v')  # Paste the copied data into Notepad