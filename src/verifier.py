import keyboard, time, pyautogui

def verification():
        while True:
            try:
            # On cherche l'image sur l'écran avec une tolérance (confidence) de 80%
                emplacement = pyautogui.locateOnScreen("image/rentrer2.png", confidence=0.8)
                emplacement2 = pyautogui.locateOnScreen("image/accelerer.png", confidence=0.8)

                if emplacement is not None:
                    print("Rentrer à la maison...")
                    keyboard.press_and_release('space') # bouton rentrer
                    time.sleep(0.2)
                    return True
                
                if emplacement2 is not None:
                    print("Accelerer...")
                    keyboard.press_and_release('g') # bouton accelerer
                    time.sleep(0.2)
                    return True
            except:
                pass
