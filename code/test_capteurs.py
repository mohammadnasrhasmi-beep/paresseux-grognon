# test_capteurs.py - Livrable 2 : lecture separee des deux capteurs
import time
import config
from capteurs import CapteurLumiere, CapteurTactile

lumiere = CapteurLumiere(config.PIN_LUMIERE)
tactile = CapteurTactile(config.PIN_TACTILE)

INTERVALLE_AFFICHAGE_MS = 300
dernier_affichage = time.ticks_ms()

print("Test capteurs - cache le TEMT6000 / eclaire-le, touche le module touch")
while True:
    maintenant = time.ticks_ms()

    if tactile.vient_d_etre_touche():
        print(">>> TOUCHE !")

    if time.ticks_diff(maintenant, dernier_affichage) >= INTERVALLE_AFFICHAGE_MS:
        dernier_affichage = maintenant
        print("Lumiere brut:", lumiere.lire_brut(),
              "| moyenne %:", lumiere.pourcentage(),
              "| tactile:", tactile.est_touche())
