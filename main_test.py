import os
from time import sleep

import keyboard
from art import tprint
from colorama import init
from pyautogui import click, mouseDown, mouseUp, moveTo, FAILSAFE
from pygetwindow import getWindowsWithTitle

bot_version = 0.1

keyboard.add_hotkey("F8", lambda: os._exit(0))

init()
tprint("sp1edh4ck")

window_title = "Clash of Clans"
window = getWindowsWithTitle(window_title)

FAILSAFE = False

BTN_CUP = (90, 200)
PLAYER_X = 1340
BTN_PLAYER_DEFAULT_Y = 520
BTN_PROFILE_DEFAULT_Y = 370
BTN_INVITE = (920, 750)
BTN_BACK = (340, 110)
SWIPE_START_Y = 1220
SWIPE_END_Y = 270
BTN_PLAYER_LAP_Y = 290
BTN_PROFILE_LAP_Y = 190


def open_window():
    print("\nБот начнёт работу через 3 секунды.\n")
    sleep(1)
    window[0].minimize()
    window[0].restore()
    sleep(2)


def click_by_coords(x, y, delay=0):
    moveTo(x, y, duration=0.05)
    click()
    if delay > 0:
        sleep(delay)


def open_league():
    click_by_coords(*BTN_CUP, delay=1)


def swipe_players(lap):
    if lap == 2:
        moveTo(PLAYER_X, SWIPE_START_Y)
        mouseDown()
        moveTo(PLAYER_X, SWIPE_END_Y)
        mouseUp()
    else:
        moveTo(PLAYER_X, SWIPE_START_Y - 50)
        mouseDown()
        moveTo(PLAYER_X, SWIPE_END_Y)
        mouseUp()


def run_invites(lap, player_index):
    if lap == 1:
        attempt = 5
        while attempt > 0:
            if player_index == 1:
                click_by_coords(PLAYER_X, BTN_PLAYER_DEFAULT_Y, delay=0.1)
                click_by_coords(PLAYER_X, BTN_PROFILE_DEFAULT_Y, delay=0.7)
                # TODO: Добавить проверку на открытое окно профиля
                click_by_coords(*BTN_INVITE, delay=0.2)
                click_by_coords(*BTN_BACK, delay=0.4)
            elif player_index != 1 and player_index < 6:
                click_by_coords(PLAYER_X, BTN_PLAYER_DEFAULT_Y + 175 * (player_index - 1), delay=0.1)
                click_by_coords(PLAYER_X, BTN_PROFILE_DEFAULT_Y + 175 * (player_index - 1), delay=0.7)
                # TODO: Добавить проверку на открытое окно профиля
                click_by_coords(*BTN_INVITE, delay=0.2)
                click_by_coords(*BTN_BACK, delay=0.4)
            player_index += 1
            attempt -= 1
    elif lap > 1:
        swipe_players(lap)
        attempt = 6
        lap_increase = 1
        while attempt > 0:
            if lap_increase == 1:
                click_by_coords(PLAYER_X, BTN_PLAYER_LAP_Y, delay=0.1)
                click_by_coords(PLAYER_X, BTN_PROFILE_LAP_Y, delay=0.7)
            else:
                click_by_coords(PLAYER_X, BTN_PLAYER_LAP_Y + 175 * (lap_increase - 1), delay=0.1)
                click_by_coords(PLAYER_X, BTN_PROFILE_LAP_Y + 175 * (lap_increase - 1), delay=0.7)
            # TODO: Добавить проверку на открытое окно профиля
            click_by_coords(*BTN_INVITE, delay=0.2)
            click_by_coords(*BTN_BACK, delay=0.4)
            player_index += 1
            attempt -= 1
            lap_increase += 1
    lap += 1
    return lap, player_index


def main():
    input("\nНажмите enter для запуска бота...")
    open_window()
    open_league()
    player_index = 1
    lap = 1
    while lap < 18:
        lap, player_index = run_invites(lap, player_index)
        # print(f"Игрок #{player_index} приглашён.")
        # with open(f"logs_{bot_version}.txt", "a+", encoding="utf-8") as file:
        #     file.write(f"Игрок #{player_index} приглашён.\n")


if __name__ == "__main__":
    main()
