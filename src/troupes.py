import time, keyboard, pyautogui

troupes = ["z", "x", "c"]
positions = ["k", "j", "l", ";"]


def nombre(n, index_depart):
    keyboard.press_and_release(troupes[index_depart])

    keyboard.press_and_release(troupes[positions[0]])
    keyboard.press_and_release(troupes[positions[1]])
    keyboard.press_and_release(troupes[positions[2]])
    keyboard.press_and_release(troupes[positions[3]])