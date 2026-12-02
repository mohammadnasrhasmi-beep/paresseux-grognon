# 🦥 Le Paresseux Grognon

> Système embarqué interactif · **420-314 Programmation de plateformes embarquées** · Épreuve finale A2026

| | |
|---|---|
| **Équipe** | Mohammad-Nasr Hasmi · [Nom du coéquipier] |
| **Enseignant** | Maxime Fournier |
| **Plateforme** | Arduino Nano ESP32 (ABX00083) · MicroPython |
| **Dépôt** | [lien du dépôt] |

---

## 1. Problème et fonction du prototype

Une petite chambre (boîte) abrite un paresseux qui veut seulement dormir. Le prototype surveille en continu la **luminosité de la chambre** et fait réagir le paresseux de façon crédible :

- il **ronfle** dans le noir;
- il **se réveille** quand la lumière s'allume;
- si on laisse la lumière allumée plus de **5 secondes**, il **se fâche** (il crie et frappe les murs) jusqu'à ce qu'on l'éteigne;
- on peut le **flatter** pour le calmer.

La fonction utile démontrée est celle d'un **détecteur de lumière avec alerte progressive**, le même principe qu'une veilleuse intelligente ou une alarme qui signale une lumière oubliée. Le personnage rend la démonstration claire et facile à comprendre.

---

## 2. Scénario principal

1. **Démarrage** : calibration de la noirceur pendant 2 s (moyenne de la photocell, couvercle fermé). L'OLED affiche « Calibration… ».
2. **Sommeil** : chambre noire → le buzzer joue un ronflement lent, l'OLED montre les yeux fermés et « Zzz », la DEL RGB fait une veilleuse bleue tamisée.
3. **Réveil** : on tourne la molette, la lampe (DEL blanche) s'allume → la photocell dépasse le seuil haut. Le paresseux ouvre les yeux et un compte à rebours de 5 s démarre.
4. **Colère** : la lumière est toujours allumée après 5 s → cris (buzzer), coups dans les murs (moteur vibrant), yeux fâchés et DEL rouge. L'intensité augmente avec le temps.
5. **Retour au calme** : la lumière redescend sous le seuil bas → il se rendort. Si on le flatte (capteur tactile), il se calme 10 s.

---

## 3. Diagramme fonctionnel

![Diagramme fonctionnel](docs/diag_fonctionnel.png)

```mermaid
flowchart LR
    subgraph ENTREES[Entrées]
        PH["Photocell<br/>analogique · lumière"]
        MO["Molette (rotation)<br/>analogique · lampe"]
        TO["Capteur tactile<br/>numérique · flatter"]
        BT["3 boutons<br/>calibrer / silence / reset"]
    end

    MCU["Arduino Nano ESP32<br/>MicroPython<br/>calibration · hystérésis<br/>machine à états · ticks_ms()"]

    subgraph SORTIES[Sorties / rétroaction]
        LED["DEL blanche<br/>PWM · lampe"]
        BZ["Buzzer passif<br/>PWM · ronfle / crie"]
        VB["Moteur vibrant<br/>on/off · frappe les murs"]
        RGB["DEL RGB<br/>PWM · humeur"]
        OLED["OLED 128x32 I2C<br/>NOUVEAU · visage"]
    end

    PH --> MCU
    MO --> MCU
    TO --> MCU
    BT --> MCU
    MCU --> LED
    MCU --> BZ
    MCU --> VB
    MCU --> RGB
    MCU --> OLED
    LED -. "lumière captée" .-> PH
```

> Le schéma modifiable est dans [`docs/Paresseux_Grognon_schema.drawio`](docs/Paresseux_Grognon_schema.drawio) (à ouvrir sur [app.diagrams.net](https://app.diagrams.net)).

---

## 4. Machine à états

![Machine à états](docs/diag_etats.png)

```mermaid
stateDiagram-v2
    [*] --> CALIBRATION : démarrage
    CALIBRATION --> SOMMEIL : 2 s
    SOMMEIL --> REVEIL : lumière > seuil haut
    REVEIL --> SOMMEIL : lumière < seuil bas
    REVEIL --> COLERE : 5 s écoulées
    COLERE --> SOMMEIL : lumière < seuil bas
    COLERE --> CALME : flatté
    CALME --> REVEIL : après 10 s
    SOMMEIL --> ERREUR : photocell incohérente
    ERREUR --> CALIBRATION : valeur normale / bouton calibrer

    SOMMEIL : ronfle · yeux fermés « Zzz » · veilleuse bleue
    REVEIL : yeux ouverts · bâille · compte à rebours 5 s
    COLERE : crie + frappe les murs · DEL rouge
    CALME : sourit · silence 10 s
    ERREUR : « Je vois rien ! » · DEL qui clignote
```

---

## 5. Liste du matériel

| Composant | Rôle dans le projet | Catégorie |
|---|---|---|
| Arduino Nano ESP32 | Microcontrôleur | Plateforme |
| Photocell Sensor | Mesure la lumière dans la chambre | **Capteur analogique** |
| Capacitive Touch Sensor | Détecte qu'on flatte le paresseux | **Capteur numérique** |
| Analog Rotation Sensor | Molette : intensité de la lampe | Interaction locale |
| 3 boutons (1 gros, 2 petits) | Calibrer · mode silencieux · reset | Interaction locale |
| DEL blanche | Lampe de la chambre (gradation) | **Sortie PWM** |
| Passive Buzzer | Ronflement et cris (fréquence variable) | Sortie PWM |
| Vibration Motor Module | Frappe les murs | **Sortie on/off** |
| DEL RGB | Humeur du paresseux / veilleuse | Sortie PWM |
| OLED 128x32 I2C (SSD1306) | Visage animé + messages d'erreur | **Composant nouveau** |
| Power Bank | Alimentation autonome (USB-C) | Alimentation |
| Breadboard, fils, résistances | Montage | — |
| Boîte, mobilier, peluche | Maquette de la chambre | Maquette |

---

## 6. Branchements et numéros de broches

En MicroPython sur le Nano ESP32, on utilise le numéro **GPIO** dans `Pin()`. Tous les modules sont alimentés en **3V3** avec une **masse (GND) commune**.

> ⚠️ Correspondances préliminaires, à confirmer avec la fiche de brochage officielle du Nano ESP32.

| Composant | Broche Nano | GPIO | Mode |
|---|---|---|---|
| Photocell (signal) | A0 | 1 | ADC (entrée analogique) |
| Molette (signal) | A1 | 2 | ADC (entrée analogique) |
| Capteur tactile (SIG) | D2 | 5 | Entrée numérique |
| Gros bouton : calibrer | D3 | 6 | Entrée, `PULL_UP` |
| Petit bouton : mode silencieux | D4 | 7 | Entrée, `PULL_UP` |
| Petit bouton : reset | D7 | 10 | Entrée, `PULL_UP` |
| DEL blanche (lampe) | D5 | 8 | PWM |
| Buzzer passif | D6 | 9 | PWM (fréquence) |
| Moteur vibrant (IN) | D8 | 17 | Sortie numérique |
| DEL RGB : R / G / B | D9 / D10 / D11 | 18 / 21 / 38 | PWM ×3 |
| OLED SDA / SCL | A4 / A5 | 11 / 12 | I2C (adresse `0x3C`) |

---

## 7. Interprétation des données et robustesse

- **Filtrage** : moyenne glissante (5 à 10 lectures) sur la photocell et la molette pour éviter le bruit.
- **Calibration** : niveau de noirceur mesuré au démarrage, et refait au besoin avec le gros bouton.
- **Hystérésis** : seuil haut (réveil) = noirceur + marge, seuil bas (rendormi) plus petit. Le paresseux ne clignote donc pas entre deux états quand la lumière est près du seuil. Valeurs exactes fixées en test.
- **Non bloquant** : chaque tâche (lecture des capteurs, sons, animation OLED, minuteur de 5 s) avance avec `ticks_ms()` et `ticks_diff()`, sans `sleep()` long. Boucle principale courte.
- **Photocell débranchée ou incohérente** (valeur figée à 0 ou au maximum) → état **ERREUR** : l'OLED affiche « Je vois rien ! », la DEL RGB clignote, et le système réessaie automatiquement.
- **OLED absent** (erreur I2C au démarrage) → le système continue avec le son et les DEL.
- **Valeur hors plage** sur la molette → bornée entre 0 et 100 %.

---

## 8. Maquette

Une boîte fermée devient la chambre : un lit avec le paresseux (peluche ou figurine), l'OLED intégré comme visage, la lampe au plafond et la photocell placée à l'abri de la lumière de la classe. Le moteur vibrant est collé sur une paroi pour faire vibrer le « mur ». La molette et les boutons sont accessibles sur la façade. Le microcontrôleur et les fils sont fixés à l'arrière ou sous un faux plancher, avec un accès pour vérifier les raccordements.

---

## 9. Installation et exécution

1. Flasher MicroPython sur l'Arduino Nano ESP32.
2. Copier le pilote `ssd1306.py` sur la carte.
3. Copier `main.py` (et les autres modules du projet) sur la carte.
4. Brancher le Power Bank : le programme démarre tout seul, sans IDE.

*[À compléter quand le code sera écrit.]*

---

## 10. Fonctions principales

*[À compléter : liste des fonctions / classes et leur rôle.]*

---

## 11. Répartition du travail

| Membre | Tâches principales |
|---|---|
| Mohammad-Nasr Hasmi | Capteurs (photocell, tactile, molette), calibration, hystérésis, gestion d'erreurs, README |
| [Coéquipier] | OLED (pilote SSD1306, animations du visage), sons du buzzer, moteur vibrant, DEL RGB |
| Ensemble | Machine à états, intégration, maquette, tests, vidéo de démonstration |

Chaque membre fait ses propres push sur GitHub selon sa contribution, et les deux membres doivent comprendre l'ensemble du code pour l'examen individuel.

---

## 12. Conformité au cahier des charges

- [x] Capteur analogique : photocell (lumière)
- [x] Capteur numérique : capteur tactile capacitif
- [x] Sortie PWM : DEL blanche (lampe), buzzer passif, DEL RGB
- [x] Sortie on/off : moteur vibrant
- [x] Composant nouveau : OLED 128x32 I2C (SSD1306)
- [x] Au moins 2 états : Sommeil, Réveil, Colère, Calme, Erreur
- [x] 2 rétroactions : lumière, son, mouvement, affichage
- [x] Interaction locale : molette + 3 boutons
- [x] Autonomie : démarre seul sur batterie, sans IDE
- [x] Maquette esthétique : chambre fermée avec personnage, composants intégrés

---

## 13. Limites connues

*[À compléter après les tests.]*

---

## 14. Utilisation de l'IA

| Outil | Usage principal |
|---|---|
| Claude (Anthropic) | Choix du projet, plan du Livrable 1, schémas, structure du README |

*[À compléter au fur et à mesure : code, débogage, tests…]*

---

## 15. Sources externes

- Pilote MicroPython `ssd1306.py` : *[lien]*
- *[Autres bibliothèques ou ressources utilisées]*
