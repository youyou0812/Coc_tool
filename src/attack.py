import pyautogui
import keyboard
import time
from heroes import roi, reine, warden, championne
from troupes import nombre
from verifier import verification

def attaque():
    while True:
        try:
        # On cherche l'image sur l'écran avec une tolérance (confidence) de 80%
            emplacement = pyautogui.locateOnScreen('image/attaque3.png', confidence=0.8)

            if emplacement is not None:
                print("L'attaque commence...")
                keyboard.press_and_release('e') # bouton attaque
                time.sleep(1) 
                keyboard.press_and_release("w") # bouton chercher
                time.sleep(1)
                keyboard.press_and_release("q") # bouton chercher
                return True
        except:
            pass

def placer():
    time.sleep(2)
    nombre(8, 0)
    nombre(3, 1)
    nombre(1, 2)
    time.sleep(1)
    roi()
    warden()
    reine()
    championne()
    verification()

while True:
    attaque()
    placer()