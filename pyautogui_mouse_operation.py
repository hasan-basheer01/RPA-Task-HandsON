import pyautogui
import time


pyautogui.scroll(500)  # Scroll up 500 units

time.sleep(1)  # Wait for 1 second

pyautogui.scroll(-500)  # Scroll down 500 units
time.sleep(1)  # Wait for 1 second
pyautogui.moveTo(100, 100, duration=4)  # Move the mouse to (100, 100) over 1 second
time.sleep(1)  # Wait for 1 second

pyautogui.click(100, 100)  # Click the mouse at (100, 100)

pyautogui.rightClick(200, 200)  # Right-click the mouse at (200, 200)

pyautogui.doubleClick(300, 300)  # Double-click the mouse at (300, 300)

pyautogui.dragTo(400, 400, duration=2)  # Drag the mouse to (400, 400) over 2 seconds


 