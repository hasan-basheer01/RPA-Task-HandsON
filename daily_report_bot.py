import pyautogui
import pyperclip
import time
from datetime import datetime
from openpyxl import Workbook
import os

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 1


# -----------------------------
# STEP 1 : OPEN CHROME
# -----------------------------
print("Opening Chrome...")

pyautogui.hotkey("win", "r")
time.sleep(1)

pyautogui.write("chrome")
pyautogui.press("enter")

time.sleep(3)

# Select first Chrome profile (if profile picker appears)
pyautogui.press("tab")
time.sleep(1)
pyautogui.press("enter")

time.sleep(5)


# -----------------------------
# STEP 2 : SEARCH WEATHER
# -----------------------------
print("Searching weather...")

pyautogui.hotkey("ctrl", "l")

pyautogui.write("weather Chennai", interval=0.05)

pyautogui.press("enter")

time.sleep(5)


# -----------------------------
# STEP 3 : COPY TEMPERATURE
# -----------------------------
print("Copying temperature...")

# Click near the temperature.
# IMPORTANT:
# Move your mouse over the temperature and note its X,Y coordinates.
# Replace (220,260) with your own.
pyautogui.click(220, 260)

pyautogui.dragRel(60, 0, duration=0.3)

pyautogui.hotkey("ctrl", "c")

time.sleep(1)

temperature = pyperclip.paste()

print("Temperature:", temperature)


# -----------------------------
# STEP 4 : CREATE EXCEL
# -----------------------------
print("Creating Excel file...")

wb = Workbook()

ws = wb.active

ws.title = "Daily Report"

ws.append(["Date & Time", "Temperature", "Comment"])

current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

comment = "Good for outdoor activities"

ws.append([current_time, temperature, comment])

filename = f"daily_report_{datetime.now().strftime('%Y-%m-%d')}.xlsx"

wb.save(filename)

print(filename, "saved successfully")


# -----------------------------
# STEP 5 : OPEN EXCEL
# -----------------------------
print("Opening Excel...")

os.startfile(filename)

time.sleep(8)


# -----------------------------
# STEP 6 : TAKE SCREENSHOT
# -----------------------------
print("Taking Screenshot...")

screenshot = pyautogui.screenshot()

screenshot_name = f"daily_report_{datetime.now().strftime('%Y-%m-%d')}.png"

screenshot.save(screenshot_name)

print("Screenshot saved:", screenshot_name)

print("Assignment completed successfully.")