# test_oled.py - Livrable 2 : composant nouveau (OLED SSD1306 en I2C)
import time
from ecran import Ecran

ecran = Ecran()
if ecran.disponible():
    ecran.afficher("Paresseux", "Grognon", "Test OLED OK", ":)")
    time.sleep(2)
    compteur = 0
    t = time.ticks_ms()
    while compteur < 20:
        if time.ticks_diff(time.ticks_ms(), t) >= 500:
            t = time.ticks_ms()
            compteur += 1
            ecran.afficher("Zzz" + "z" * (compteur % 4), "", "Compteur:", str(compteur))
    print("Test OLED termine")
else:
    print("Verifie les fils SDA/SCL et l'alimentation 3V3 de l'OLED")
