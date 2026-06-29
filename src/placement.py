import time, keyboard

troupes = ["z", "x", "c"]
positions = ["k", "j", "l", "d"]


def nombre(n, index_depart):
    keyboard.press_and_release(troupes[index_depart])
    for nbr in range(n):
        keyboard.press_and_release(positions[(nbr%4)])
        time.sleep(0.2)

def lightning():
    keyboard.press_and_release("p")
    for nbr in range(5):
        keyboard.press_and_release(positions[(nbr%4)])
        time.sleep(0.2)