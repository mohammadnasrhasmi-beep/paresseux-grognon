# capteurs.py - Lecture des capteurs
from machine import ADC, Pin
import time


class CapteurLumiere:
    """TEMT6000 : lecture analogique filtree par moyenne glissante."""

    def __init__(self, pin, taille_moyenne=8):
        self.adc = ADC(Pin(pin))
        self.adc.atten(ADC.ATTN_11DB)  # plage de lecture ~0 a 3.3 V
        self.taille = taille_moyenne
        self.valeurs = []

    def lire_brut(self):
        return self.adc.read_u16()  # 0 a 65535

    def lire(self):
        """Ajoute une lecture et retourne la moyenne glissante."""
        self.valeurs.append(self.lire_brut())
        if len(self.valeurs) > self.taille:
            self.valeurs.pop(0)
        return sum(self.valeurs) // len(self.valeurs)

    def pourcentage(self):
        return self.lire() * 100 // 65535


class CapteurTactile:
    """Module touch (TTP223) : sortie 1 quand on touche."""

    def __init__(self, pin, anti_rebond_ms=50):
        self.pin = Pin(pin, Pin.IN)
        self.etat = self.pin.value()
        self.dernier_changement = time.ticks_ms()
        self.anti_rebond_ms = anti_rebond_ms

    def est_touche(self):
        return self.pin.value() == 1

    def vient_d_etre_touche(self):
        """Vrai une seule fois, au moment ou on commence a toucher."""
        maintenant = time.ticks_ms()
        valeur = self.pin.value()
        if valeur != self.etat and time.ticks_diff(maintenant, self.dernier_changement) > self.anti_rebond_ms:
            self.etat = valeur
            self.dernier_changement = maintenant
            return valeur == 1
        return False
