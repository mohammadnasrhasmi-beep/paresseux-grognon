# test_sorties.py - Livrable 2 : commande separee des deux sorties (+ buzzer)
# Lampe : monte et descend en PWM | Moteur : on/off aux 2 s | Buzzer : 3 notes en boucle
import time
import config
from sorties import Lampe, Buzzer, MoteurMur

lampe = Lampe(config.PIN_LAMPE)
buzzer = Buzzer(config.PIN_BUZZER)
moteur = MoteurMur(config.PIN_MOTEUR)

NOTES = [262, 330, 392]  # do, mi, sol
DUREE_NOTE_MS = 300

intensite, pas = 0, 5
t_lampe = t_moteur = t_buzzer = time.ticks_ms()
note = 0

print("Test sorties - Ctrl+C pour arreter")
try:
    while True:
        maintenant = time.ticks_ms()

        # Lampe PWM : +/- 5 % toutes les 50 ms
        if time.ticks_diff(maintenant, t_lampe) >= 50:
            t_lampe = maintenant
            intensite += pas
            if intensite >= 100 or intensite <= 0:
                pas = -pas
            lampe.regler(intensite)

        # Moteur on/off : bascule toutes les 2 s
        if time.ticks_diff(maintenant, t_moteur) >= 2000:
            t_moteur = maintenant
            if moteur.est_allume():
                moteur.eteindre()
            else:
                moteur.allumer()
            print("Moteur:", "ON" if moteur.est_allume() else "OFF")

        # Buzzer : change de note toutes les 300 ms
        if time.ticks_diff(maintenant, t_buzzer) >= DUREE_NOTE_MS:
            t_buzzer = maintenant
            buzzer.jouer(NOTES[note])
            note = (note + 1) % len(NOTES)
finally:
    lampe.eteindre()
    moteur.eteindre()
    buzzer.arreter()
