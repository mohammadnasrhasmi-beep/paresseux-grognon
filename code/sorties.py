# sorties.py - Commande des sorties
from machine import Pin, PWM


class Lampe:
    """Module LED 3W commande en PWM (0 a 100 %)."""

    def __init__(self, pin, freq=1000):
        self.pwm = PWM(Pin(pin), freq=freq, duty_u16=0)

    def regler(self, pourcent):
        pourcent = max(0, min(100, pourcent))  # borne la valeur
        self.pwm.duty_u16(pourcent * 65535 // 100)

    def eteindre(self):
        self.regler(0)


class Buzzer:
    """Module buzzer. Passif : joue des tons. Actif : bip a chaque jouer()."""

    def __init__(self, pin):
        self.pwm = PWM(Pin(pin), freq=440, duty_u16=0)

    def jouer(self, frequence):
        self.pwm.freq(frequence)
        self.pwm.duty_u16(32768)  # 50 %

    def arreter(self):
        self.pwm.duty_u16(0)


class MoteurMur:
    """Moteur on/off (via L293D, relais ou module vibrant)."""

    def __init__(self, pin):
        self.pin = Pin(pin, Pin.OUT, value=0)

    def allumer(self):
        self.pin.value(1)

    def eteindre(self):
        self.pin.value(0)

    def est_allume(self):
        return self.pin.value() == 1
