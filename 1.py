import time

import keyboard
import pyautogui

print("Наведи курсор на пиксель и нажми F8 для считывания цвета и координат. ESC для выхода.")

while True:
    if keyboard.is_pressed("ESC"):
        print("Выход")
        break
    if keyboard.is_pressed("F8"):
        x, y = pyautogui.position()
        color = pyautogui.screenshot().getpixel((x, y))
        print(f"Координаты: ({x}, {y}) Цвет: {color}")
        time.sleep(0.5)  # чтобы F8 не сработал несколько раз подряд
