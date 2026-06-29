import time, keyboard

troupes = ["z", "x", "c"]
positions = ["k", "j", "l", "d"]
positions_rage = ["s", "r", "y", "t"]


def nombre(n, index_depart):
    keyboard.press_and_release(troupes[index_depart])
    for nbr in range(n+1):
        keyboard.press_and_release(positions[(nbr%4)])
        time.sleep(0.2)

def rage():
    keyboard.press_and_release("p")
    for nbr in range(6):
        keyboard.press_and_release(positions_rage[(nbr%4)])
        time.sleep(0.2)