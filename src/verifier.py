import keyboard, time, pyautogui
import cv2
import numpy as np

def detecter_image(chemin_template, threshold=0.8):
    # 1. Capture de l'écran et conversion pour OpenCV
    screenshot = pyautogui.screenshot()
    screenshot_np = np.array(screenshot)
    screen_bgr = cv2.cvtColor(screenshot_np, cv2.COLOR_RGB2BGR)
    screen_gray = cv2.cvtColor(screen_bgr, cv2.COLOR_BGR2GRAY)
    
    # 2. Lecture de l'image cible en niveaux de gris
    template = cv2.imread(chemin_template, cv2.IMREAD_GRAYSCALE)
    if template is None:
        return False
        
    # 3. Match de l'image sur l'écran
    res = cv2.matchTemplate(screen_gray, template, cv2.TM_CCOEFF_NORMED)
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)
    
    # Si le taux de ressemblance est supérieur au seuil, c'est trouvé
    if max_val >= threshold:
        return True
    return False

def verification():
    while True:
        try:
            # Recherche des deux images avec OpenCV
            if detecter_image("image/rentrer.png", threshold=0.8):
                print("Rentrer...")
                keyboard.press_and_release('u')
                time.sleep(0.2)
                return True
            
            if detecter_image("image/accelerer.png", threshold=0.8):
                print("Acceleration...")
                keyboard.press_and_release('g')
                time.sleep(0.2)
                
        except:
            time.sleep(0.1)
            
        time.sleep(0.1)
