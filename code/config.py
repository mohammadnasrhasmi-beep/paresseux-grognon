# config.py - Numeros de broches (GPIO du Nano ESP32) et constantes
# A CONFIRMER avec la fiche de brochage officielle du Nano ESP32.

PIN_LUMIERE = 1   # A0 -> TEMT6000 (S)           capteur analogique
PIN_TACTILE = 5   # D2 -> Touch module (S)        capteur numerique
PIN_LAMPE = 8     # D5 -> Module LED 3W (S)       sortie PWM
PIN_BUZZER = 9    # D6 -> Module buzzer (S)       sortie PWM
PIN_MOTEUR = 17   # D8 -> moteur (via pilote)     sortie on/off
PIN_SDA = 11      # A4 -> OLED SDA                I2C
PIN_SCL = 12      # A5 -> OLED SCL                I2C

OLED_LARGEUR = 128
OLED_HAUTEUR = 32
OLED_ADRESSE = 0x3C

ADC_MAX = 65535   # valeur max de read_u16()
