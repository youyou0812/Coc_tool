import pyautogui
import keyboard
import time
from src import heroes
from src import placement
from src import verifier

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
    placement.nombre(8, 0)
    placement.nombre(3, 1)
    placement.nombre(1, 2)
    time.sleep(0.2)
    heroes.roi()
    heroes.warden()
    heroes.reine()
    heroes.championne()
    time.sleep(0.2)
    placement.lightning()
    verifier.verification()
