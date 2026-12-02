# ecran.py - Ecran OLED 128x32 I2C (SSD1306) - composant nouveau
# Pilote requis sur la carte : mpremote mip install ssd1306
from machine import Pin, I2C
import config


class Ecran:
    """Si l'ecran est absent ou mal branche, le programme continue sans lui."""

    def __init__(self):
        self.oled = None
        try:
            import ssd1306
            i2c = I2C(0, sda=Pin(config.PIN_SDA), scl=Pin(config.PIN_SCL), freq=400000)
            adresses = i2c.scan()
            print("Adresses I2C trouvees :", [hex(a) for a in adresses])
            if config.OLED_ADRESSE not in adresses:
                raise OSError("OLED introuvable a l'adresse 0x3C")
            self.oled = ssd1306.SSD1306_I2C(config.OLED_LARGEUR, config.OLED_HAUTEUR, i2c)
        except (ImportError, OSError) as erreur:
            print("Ecran desactive :", erreur)

    def disponible(self):
        return self.oled is not None

    def afficher(self, *lignes):
        """Affiche jusqu'a 4 lignes de 16 caracteres (police 8x8, sans accents)."""
        if not self.oled:
            return
        self.oled.fill(0)
        for i, ligne in enumerate(lignes[:4]):
            self.oled.text(ligne, 0, i * 8)
        self.oled.show()
