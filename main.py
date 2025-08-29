# import pyautogui
# import keyboard
# import time
# import sys

# # -----------------------------
# # Настройки координат
# # -----------------------------
# BTN_CUP = (90, 200)

# PLAYER_X = 400
# PLAYER_Y_SLOTS = [524, 691, 865, 1044, 1216]
# PROFILE_X = 1340
# PROFILE_Y_SLOTS = [372, 549, 723, 896, 1014]

# PLAYER_Y_SLOTS_NEXT = [299, 472, 641, 817, 992, 1164]
# PROFILE_Y_SLOTS_NEXT = [185, 326, 498, 671, 847, 1019]

# CHECK_PLAYERS_LIST_POS = (2066, 456)
# CHECK_PLAYERS_LIST_COLOR = (173, 158, 153)  # #AD9E99

# CHECK_PLAYER_PAGE_POS = (401, 283)
# CHECK_PLAYER_PAGE_COLOR = (186, 184, 168)  # #BAB8A8

# BTN_INVITE = (920, 750)
# BTN_BACK = (340, 110)

# SWIPE_START = (400, 1220)
# SWIPE_END = (400, 270)

# TOTAL_PLAYERS = 100
# DELAY_BEFORE_START = 3

# # -----------------------------
# # Функции
# # -----------------------------
# def check_exit():
#     if keyboard.is_pressed("F8"):
#         print("F8 нажата — скрипт остановлен!")
#         sys.exit(0)

# def is_page_loaded_grid(center_pos, target_color, tolerance=20):
#     """Проверка 5x5 пикселей вокруг центра"""
#     for dx in range(-2, 3):
#         for dy in range(-2, 3):
#             x = center_pos[0] + dx
#             y = center_pos[1] + dy
#             if pyautogui.pixelMatchesColor(x, y, target_color, tolerance=tolerance):
#                 return True
#     return False

# def wait_for_page(center_pos, target_color, max_wait=10):
#     """Ждём загрузку страницы с таймаутом"""
#     elapsed = 0
#     interval = 0.5
#     while elapsed < max_wait:
#         check_exit()
#         if is_page_loaded_grid(center_pos, target_color):
#             return True
#         time.sleep(interval)
#         elapsed += interval
#     return False

# def click(x, y, post_delay=0.0):
#     check_exit()
#     pyautogui.moveTo(x, y, duration=0.05)
#     pyautogui.click()
#     if post_delay > 0:
#         time.sleep(post_delay)

# def swipe():
#     check_exit()
#     pyautogui.moveTo(*SWIPE_START, duration=0.05)
#     pyautogui.mouseDown()
#     pyautogui.moveTo(*SWIPE_END, duration=0.4)
#     pyautogui.mouseUp()
#     time.sleep(0.1)
#     pyautogui.moveTo(50, 50, duration=0.05)

# def get_slot_index(player_index):
#     if player_index <= 5:
#         return player_index - 1, PLAYER_Y_SLOTS, PROFILE_Y_SLOTS
#     else:
#         pos_in_block = (player_index - 6) % len(PLAYER_Y_SLOTS_NEXT)
#         return pos_in_block, PLAYER_Y_SLOTS_NEXT, PROFILE_Y_SLOTS_NEXT

# # -----------------------------
# # Основной цикл
# # -----------------------------
# def main():
#     print(f"Скрипт стартует через {DELAY_BEFORE_START} сек. Переключите окно эмулятора.")
#     time.sleep(DELAY_BEFORE_START)

#     # 1) Клик по кубку
#     click(*BTN_CUP, post_delay=2)

#     # 2) Проверка загрузки страницы после кубка
#     if not wait_for_page(CHECK_PLAYERS_LIST_POS, CHECK_PLAYERS_LIST_COLOR, max_wait=10):
#         print("Страница со списком игроков не загрузилась за 10 секунд — скрипт остановлен")
#         return
#     print("Страница со списком игроков загружена")

#     for player_index in range(1, TOTAL_PLAYERS + 1):
#         check_exit()
#         slot_idx, player_y_list, profile_y_list = get_slot_index(player_index)
#         y_player = player_y_list[slot_idx]
#         y_profile = profile_y_list[slot_idx]

#         # 3) Клик по игроку
#         click(PLAYER_X, y_player, post_delay=0.5)

#         # 4) Клик по профилю
#         click(PROFILE_X, y_profile, post_delay=1.0)

#         # 5) Ждём загрузку страницы профиля
#         if not wait_for_page(CHECK_PLAYER_PAGE_POS, CHECK_PLAYER_PAGE_COLOR, max_wait=10):
#             print(f"Страница профиля игрока {player_index} не загрузилась — жду дополнительно 10 секунд")
#             if not wait_for_page(CHECK_PLAYER_PAGE_POS, CHECK_PLAYER_PAGE_COLOR, max_wait=10):
#                 print(f"Профиль игрока {player_index} не загрузился — пропускаем")
#                 continue

#         # 6) Пригласить
#         click(920, 750)

#         # 7) Назад дважды
#         click(340, 110)
#         click(340, 110, post_delay=0.5)

#         # 8) Свайп после блока
#         if player_index > 1:
#             if player_index == 5 or (player_index > 5 and (player_index - 5) % len(PLAYER_Y_SLOTS_NEXT) == 0):
#                 swipe()

#     print("Все 100 игроков обработаны — скрипт завершён.")

# # -----------------------------
# if __name__ == "__main__":
#     main()



















import sys
import time

import keyboard
import pyautogui

# -----------------------------
# Настройки координат
# -----------------------------
BTN_CUP = (90, 200)
BTN_INVITE = (920, 750)
BTN_BACK = (340, 110)
SWIPE_START = (400, 1220)
SWIPE_END = (400, 270)

PLAYER_X = 400
PROFILE_X = 1340
PROFILE_Y_OFFSET = -150  # смещение кнопки профиля относительно Y игрока

CHECK_PLAYERS_LIST_POS = (2066, 456)
CHECK_PLAYERS_LIST_COLOR = (173, 158, 153)
CHECK_PLAYER_PAGE_POS = (401, 283)
CHECK_PLAYER_PAGE_COLOR = (186, 184, 168)

TOTAL_PLAYERS = 100
DELAY_BEFORE_START = 3
POST_CLICK_PLAYER = 0.5
POST_CLICK_PROFILE = 1.0
POST_BACK_DELAY = 0.5

# -----------------------------
# Шаблон Y координат слотов на экране
# -----------------------------
# Первая страница
PAGE_SLOT_Y = [524, 691, 865, 1044, 1216]
# После свайпа новые слоты
NEXT_PAGE_SLOT_Y = [299, 472, 641, 817, 992, 1164]

def check_exit():
    if keyboard.is_pressed("F8"):
        print("F8 нажата — скрипт остановлен!")
        sys.exit(0)

def is_page_loaded(center_pos, target_color, tolerance=20):
    """Проверка 5x5 пикселей вокруг центра"""
    for dx in range(-2,3):
        for dy in range(-2,3):
            x = center_pos[0]+dx
            y = center_pos[1]+dy
            if pyautogui.pixelMatchesColor(x,y,target_color,tolerance=tolerance):
                return True
    return False

def wait_for_page(center_pos, target_color, max_wait=10):
    elapsed = 0
    interval = 0.5
    while elapsed < max_wait:
        check_exit()
        if is_page_loaded(center_pos,target_color):
            return True
        time.sleep(interval)
        elapsed += interval
    return False

def click(x, y, post_delay=0.0):
    check_exit()
    pyautogui.moveTo(x, y, duration=0.05)
    pyautogui.click()
    if post_delay>0:
        time.sleep(post_delay)

def swipe():
    check_exit()
    pyautogui.moveTo(*SWIPE_START, duration=0.05)
    pyautogui.mouseDown()
    pyautogui.moveTo(*SWIPE_END, duration=0.4)
    pyautogui.mouseUp()
    time.sleep(0.1)
    pyautogui.moveTo(50,50,duration=0.05)

# -----------------------------
# Основной цикл
# -----------------------------
def main():
    print(f"Скрипт стартует через {DELAY_BEFORE_START} сек. Переключите окно эмулятора.")
    time.sleep(DELAY_BEFORE_START)

    # Клик по кубку
    click(*BTN_CUP, post_delay=POST_CLICK_PLAYER)
    time.sleep(1)

    # Ждём загрузку страницы со списком игроков
    # if not wait_for_page(CHECK_PLAYERS_LIST_POS,CHECK_PLAYERS_LIST_COLOR, max_wait=10):
    #     print("Страница со списком игроков не загрузилась — скрипт остановлен")
    #     return
    # print("Страница со списком игроков загружена")

    player_count = 0
    page_index = 0  # для определения какой набор слотов использовать
    while player_count < TOTAL_PLAYERS:
        check_exit()
        # Определяем текущие слоты
        if page_index == 0:
            slots_y = PAGE_SLOT_Y
        else:
            slots_y = NEXT_PAGE_SLOT_Y

        for y in slots_y:
            player_count += 1
            if player_count > TOTAL_PLAYERS:
                break
            print(f"Обрабатываем игрока {player_count}")

            # Клик по игроку
            click(PLAYER_X, y, post_delay=POST_CLICK_PLAYER)

            # Клик по профилю
            click(PROFILE_X, y + PROFILE_Y_OFFSET, post_delay=POST_CLICK_PROFILE)

            # Ждём загрузку страницы профиля
            # if not wait_for_page(CHECK_PLAYER_PAGE_POS,CHECK_PLAYER_PAGE_COLOR,max_wait=10):
            #     print(f"Профиль игрока {player_count} не загрузился — пропускаем")
            #     continue

            time.sleep(0.3)

            # Приглашение
            click(BTN_INVITE[0], BTN_INVITE[1])

            # Назад дважды
            click(BTN_BACK[0], BTN_BACK[1])
            click(BTN_BACK[0], BTN_BACK[1], post_delay=POST_BACK_DELAY)

        # После обработки всех видимых слотов делаем свайп
        swipe()
        page_index += 1

    print("Все 100 игроков обработаны — скрипт завершён.")

if __name__=="__main__":
    main()
