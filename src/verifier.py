import keyboard, time, pyautogui

def verification():
        while True:
            try:
            # On cherche l'image sur l'écran avec une tolérance (confidence) de 80%
                emplacement = pyautogui.locateOnScreen('image/rentrer.png', confidence=0.8)
                emplacement2 = pyautogui.locateOnScreen('image/accelerer.png', confidence=0.8)
                emplacement3 = pyautogui.locateOnScreen('image/terminer.png', confidence=0.8)

                if emplacement is not None:
                    print("Rentrer à la maison...")
                    keyboard.press_and_release('space') # bouton rentrer
                    time.sleep(1)
                    return True
                if emplacement2 is not None:
                        print("Accelerer...")
                        keyboard.press_and_release('g') # bouton accelerer
                        time.sleep(1)
                        return True
                if emplacement3 is not None:
                        print("Terminer...")
                        keyboard.press_and_release('f') # bouton terminer
                        time.sleep(1)
                        return True
            except:
                pass