"""Bâtiment : menuiseries, confort, réseaux, incendie, plans."""
from dessin import *

BAT = "Bâtiment et second œuvre"


@scene(BAT, """
dormant|Dormant|Window frame|Cadre fixe d'une porte ou d'une fenêtre, scellé dans le mur.|The fixed frame of a door or window, built into the wall.
ouvrant|Ouvrant|Sash|Partie mobile d'une fenêtre ou d'une porte.|The moving part of a window or door.
vitrage|Double vitrage|Double glazing|Deux vitres séparées par un espace d'air ou de gaz qui isole de la chaleur et du bruit.|Two panes separated by an air or gas gap that insulate against heat and noise.
volet|Volet roulant|Roller shutter|Fermeture faite de lames qui s'enroulent au-dessus de la fenêtre.|A closure of slats that roll up above the window.
coffre|Coffre de volet roulant|Shutter box|Caisson au-dessus de la fenêtre qui reçoit le volet enroulé.|The box above the window that holds the rolled shutter.
rejingot|Rejingot|Sill upstand|Relevé à l'arrière d'un appui de fenêtre qui empêche l'eau de passer sous le dormant.|A raised lip at the back of a sill that stops water getting under the frame.
larmier|Larmier|Drip groove|Rainure sous un rebord qui fait tomber les gouttes avant qu'elles atteignent le mur.|A groove under a ledge that makes drops fall before reaching the wall.
seuil|Seuil|Threshold|Partie basse d'une porte, sur laquelle on passe.|The bottom part of a doorway that you step over.
chambranle|Chambranle|Door casing|Encadrement qui couvre la jonction entre le dormant et le mur.|The trim covering the joint between the frame and the wall.
""")
def menuiserie(s):
    s += R(230, 16, 80, 40, BRICK) + R(230, 306, 80, 46, BRICK)
    s.rect("coffre", 230, 56, 80, 54, "#D1D5DB")
    s.circ("volet", 262, 83, 19, "#9CA3AF")
    for y in range(112, 186, 10):
        s.rect("volet", 238, y, 9, 9, "#9CA3AF")
    for y in (110, 246):
        s.rect("dormant", 268, y, 36, 16, WOOD)
    for y in (126, 230):
        s.rect("ouvrant", 270, y, 32, 16, "#D9A86C")
    for x in (280, 292):
        s.line("vitrage", x, 142, x, 230, "#3B82C4", 3.4)
    s.poly(None, [(196, 294), (284, 278), (304, 278), (304, 306), (196, 306)], CONC)
    s.rect("rejingot", 284, 262, 20, 16, CONC)
    s.circ("larmier", 210, 306, 5, PAPER)
    s.rect("chambranle", 466, 56, 116, 266, "#E7D3B1")
    s.rect("dormant", 478, 68, 92, 254, WOOD)
    s.rect("ouvrant", 488, 78, 72, 244, "#D9A86C")
    s += CIRC(548, 204, 5, INK)
    s.rect("seuil", 460, 322, 128, 11, "#9CA3AF")
    s.colonne("g", [("coffre", "Coffre de volet roulant", "Shutter box", (232, 70)),
                    ("dormant", "Dormant", "Window frame", (270, 118)),
                    ("volet", "Volet roulant", "Roller shutter", (240, 156)),
                    ("vitrage", "Double vitrage", "Double glazing", (280, 196)),
                    ("rejingot", "Rejingot", "Sill upstand", (288, 270)),
                    ("larmier", "Larmier", "Drip groove", (210, 308))], y0=30, pas=56)
    s.tag("chambranle", 706, 44, "Chambranle", "Door casing", (578, 70), "end")
    s.tag("ouvrant", 706, 170, "Ouvrant", "Sash", (540, 170), "end")
    s.tag("seuil", 706, 326, "Seuil", "Threshold", (586, 328), "end")


@scene(BAT, """
ite|Isolation par l'extérieur|External insulation|Isolant posé sur la face extérieure des murs, puis protégé par un enduit ou un bardage.|Insulation fixed to the outside of walls and protected by render or cladding.
iti|Isolation par l'intérieur|Internal insulation|Isolant posé sur la face intérieure des murs, derrière une contre-cloison.|Insulation fixed to the inside of walls behind a lining.
pont|Pont thermique|Thermal bridge|Zone où la chaleur fuit plus facilement, souvent à la jonction d'une dalle et d'un mur.|A spot where heat leaks more easily, often where a slab meets a wall.
rupteur|Rupteur de pont thermique|Thermal break|Élément isolant inséré dans la structure pour couper un pont thermique.|An insulating element built into the structure to cut a thermal bridge.
condensation|Condensation|Condensation|Eau qui se forme quand l'air humide touche une surface froide.|Water that forms when moist air touches a cold surface.
vmc|Ventilation mécanique contrôlée|Mechanical ventilation|Système à moteur qui renouvelle l'air intérieur et évacue l'humidité.|A fan system that renews indoor air and removes moisture.
""")
def confort(s):
    s.separations(3, 2)
    for k, x_mur, x_iso in (("ite", 120, 98), ("iti", 344, 376)):
        s += R(x_mur, 22, 32, 100, BRICK)
        s.rect(k, x_iso, 22, 22, 100, "#FCE7A2")
    s.txt(56, 76, "dehors", 13, MUTED, 500, "middle", italic=True)
    s.txt(188, 76, "dedans", 13, MUTED, 500, "middle", italic=True)
    s.txt(296, 76, "dehors", 13, MUTED, 500, "middle", italic=True)
    s.txt(434, 76, "dedans", 13, MUTED, 500, "middle", italic=True)
    s.tag("ite", 120, 148, "Isolation par l'extérieur", "External insulation", None, "middle")
    s.tag("iti", 360, 148, "Isolation par l'intérieur", "Internal insulation", None, "middle")
    s += R(586, 20, 26, 104, BRICK)
    s.rect("pont", 586, 62, 110, 20, CONC)
    for y in (64, 72, 80):
        s.arrow("pont", 612, y, 548, y, REBAR, 2.4, 9)
    s.tag("pont", 600, 148, "Pont thermique", "Thermal bridge", None, "middle")
    s += R(104, 196, 26, 108, BRICK) + R(146, 242, 68, 20, CONC)
    s.rect("rupteur", 130, 242, 16, 20, "#FCE7A2")
    s.arrow("rupteur", 176, 224, 140, 242, REBAR, 2, 8)
    s.tag("rupteur", 120, 328, "Rupteur de pont thermique", "Thermal break", None, "middle")
    s += R(312, 192, 96, 106, GLASS, INK, 3) + L(360, 192, 360, 298, INK, 2)
    for x, y in ((328, 230), (340, 258), (326, 272), (376, 244), (392, 270), (384, 222), (344, 214)):
        s.path("condensation", f"M{x},{y} q-6,10 0,13 q6,-3 0,-13 Z", LOAD, 1.4, "#A9D3EE")
    s.tag("condensation", 360, 328, "Condensation", "Condensation", None, "middle")
    s += P([(530, 236), (600, 190), (670, 236)], "#E7D3B1") + R(544, 236, 112, 62, "#FFFFFF")
    s.rect("vmc", 580, 214, 40, 18, "#6B7280")
    s.arrow("vmc", 600, 214, 600, 176, REBAR, 3, 10)
    s.arrow("vmc", 510, 268, 552, 268, LOAD, 2.6, 9)
    s.arrow("vmc", 578, 270, 594, 236, LOAD, 2.6, 9)
    s.tag("vmc", 600, 328, "VMC", "Mechanical ventilation", None, "middle")


@scene(BAT, """
resistance|Résistance thermique|Thermal resistance|Capacité d'une couche à freiner la chaleur : épaisseur divisée par la conductivité, en m²·K/W.|The ability of a layer to slow heat: thickness divided by conductivity, in m²·K/W.
conductivite|Conductivité thermique|Thermal conductivity|Aptitude d'un matériau à laisser passer la chaleur. Plus λ est faible, plus il isole.|How readily a material passes heat. The lower λ is, the better it insulates.
u|Coefficient U|U value|Chaleur qui traverse 1 m² de paroi pour 1 degré d'écart. Plus U est faible, mieux elle isole.|Heat crossing 1 m² of wall per degree of difference. The lower U, the better it insulates.
inertie|Inertie thermique|Thermal mass|Capacité d'un matériau à stocker la chaleur et à la restituer lentement.|The ability of a material to store heat and release it slowly.
""")
def grandeurs_thermiques(s):
    s.separations(2, 2)
    s.rect("resistance", 140, 24, 50, 80, "#FCE7A2")
    s.dim("resistance", 140, 114, 190, 114, "e", 40, 5)
    s.txt(206, 70, "R = e / λ", 18, INK, 700, "start", "resistance")
    s.tag("resistance", 180, 148, "Résistance thermique", "Thermal resistance", None, "middle")
    s.rect("conductivite", 440, 46, 180, 38, "#CBAF7A")
    s += R(420, 46, 20, 38, "#F4A582") + R(620, 46, 20, 38, "#A9D3EE")
    for x in (462, 516, 570):
        s.arrow("conductivite", x, 65, x + 34, 65, REBAR, 3, 10)
    s.txt(530, 34, "λ", 20, INK, 700, "middle", "conductivite")
    s.tag("conductivite", 540, 148, "Conductivité thermique", "Thermal conductivity", None, "middle")
    s.rect("u", 156, 192, 22, 104, BRICK)
    s.rect("u", 178, 192, 16, 104, "#FCE7A2")
    for y in (214, 244, 274):
        s.arrow("u", 108, y, 242, y, REBAR, 2.4, 9)
    s.txt(268, 249, "U = 1 / R", 18, INK, 700, "start", "u")
    s.tag("u", 180, 328, "Coefficient U", "U value", None, "middle")
    s += CIRC(440, 214, 18, "#FBBF24")
    s.rect("inertie", 540, 196, 46, 96, ROCK)
    s.arrow("inertie", 464, 224, 536, 238, "#D97706", 3, 10)
    s.arrow("inertie", 590, 256, 648, 256, REBAR, 2.4, 9)
    s.arrow("inertie", 590, 276, 648, 276, REBAR, 2.4, 9)
    s.tag("inertie", 540, 328, "Inertie thermique", "Thermal mass", None, "middle")


@scene(BAT, """
colonne|Colonne montante|Rising main|Canalisation verticale qui distribue l'eau ou l'électricité aux étages.|A vertical main that distributes water or power to the floors.
chute|Chute d'eaux usées|Soil stack|Tuyau vertical qui recueille les eaux usées des étages.|The vertical pipe that collects waste water from the floors.
siphon|Siphon|Trap|Coude qui retient de l'eau pour bloquer les mauvaises odeurs.|A bend that holds water to block bad smells.
event|Ventilation de chute|Vent stack|Prolongement de la chute jusqu'en toiture pour empêcher les siphons de se vider.|The extension of the stack to the roof that stops traps being sucked dry.
compteur|Compteur d'eau|Water meter|Appareil qui mesure le volume d'eau consommé.|The device that measures the water used.
chauffe|Chauffe-eau|Water heater|Appareil qui produit et stocke l'eau chaude sanitaire.|A device that heats and stores domestic hot water.
surpresseur|Surpresseur|Booster pump|Pompe qui augmente la pression de l'eau pour alimenter les étages élevés.|A pump that raises water pressure to supply upper floors.
bache|Bâche à eau|Water storage tank|Réservoir qui stocke l'eau au pied du bâtiment avant de la pomper.|A tank that stores water at the base of a building before it is pumped.
tableau_e|Tableau électrique|Distribution board|Coffret qui regroupe les protections et répartit le courant dans les circuits.|A panel with the protective devices that feeds the circuits.
terre_e|Prise de terre|Earthing|Conducteur relié au sol qui évacue les fuites de courant et protège les personnes.|A conductor into the ground that carries leakage current away and protects people.
""")
def reseaux_batiment(s):
    s += R(200, 320, 320, 40, SOIL, "none", 0) + L(190, 320, 530, 320, INK, 2)
    s += R(214, 50, 292, 270, "#FFFFFF")
    for y in (140, 230):
        s += R(214, y - 5, 292, 10, CONC)
    s.rect("bache", 224, 282, 54, 36, WATER)
    s.circ("surpresseur", 302, 300, 13, "#D1D5DB")
    s.line("colonne", 315, 300, 330, 300, LOAD, 5)
    s.line("colonne", 330, 302, 330, 80, LOAD, 5)
    for y in (118, 208):
        s.line("colonne", 330, y, 360, y, LOAD, 3)
    s.line("colonne", 278, 300, 290, 300, LOAD, 5)
    s.circ("compteur", 254, 260, 10)
    s.line("compteur", 200, 260, 244, 260, LOAD, 3)
    s.line("compteur", 254, 270, 254, 282, LOAD, 3)
    s.line("chute", 470, 58, 470, 340, "#8A5A2B", 8)
    s.line("event", 470, 24, 470, 56, "#8A5A2B", 8)
    s += R(404, 176, 40, 10, "#E5E7EB")
    s.path("siphon", "M424,186 v14 q0,9 9,9 q9,0 9,-9 v-4 q0,-6 8,-4 L466,200", "#8A5A2B", 4)
    s.rect("chauffe", 362, 66, 34, 52, "#F3F4F6", INK, 1.6, 12)
    s += CIRC(379, 104, 4, REBAR)
    s.rect("tableau_e", 232, 164, 36, 44, "#D1D5DB")
    for y in (176, 188, 200):
        s += L(238, y, 262, y, INK, 2)
    s.line("terre_e", 232, 208, 204, 250, GREEN, 3)
    s.line("terre_e", 204, 250, 204, 348, GREEN, 4)
    s.colonne("g", [("tableau_e", "Tableau électrique", "Distribution board", (234, 178)),
                    ("compteur", "Compteur d'eau", "Water meter", (246, 260)),
                    ("bache", "Bâche à eau", "Water storage tank", (228, 292)),
                    ("terre_e", "Prise de terre", "Earthing", (204, 340))], y0=130, pas=62)
    s.tag("colonne", 14, 68, "Colonne montante", "Rising main", (328, 92))
    s.tag("surpresseur", 366, 338, "Surpresseur", "Booster pump", (306, 310), "middle")
    s.tag("event", 706, 40, "Ventilation de chute", "Vent stack", (474, 34), "end")
    s.tag("chauffe", 706, 108, "Chauffe-eau", "Water heater", (396, 90), "end")
    s.tag("siphon", 706, 190, "Siphon", "Trap", (442, 206), "end")
    s.tag("chute", 706, 266, "Chute d'eaux usées", "Soil stack", (472, 270), "end")


@scene(BAT, """
issue|Issue de secours|Emergency exit|Porte qui permet d'évacuer vite et en sécurité en cas de danger.|A door for quick and safe escape in an emergency.
encloisonne|Escalier encloisonné|Enclosed stair|Escalier isolé par des parois et des portes coupe-feu pour rester praticable pendant un incendie.|A stair closed off by fire walls and doors so it stays usable in a fire.
porte_cf|Porte coupe-feu|Fire door|Porte qui résiste au feu pendant une durée donnée et se referme seule.|A door that resists fire for a set time and closes itself.
detecteur|Détecteur de fumée|Smoke detector|Appareil qui repère la fumée et déclenche l'alarme.|A device that senses smoke and raises the alarm.
sprinkler|Sprinkler|Sprinkler|Tête d'arrosage qui s'ouvre toute seule sous la chaleur pour combattre un début de feu.|A nozzle that opens by itself under heat to fight a starting fire.
extincteur|Extincteur|Fire extinguisher|Appareil portatif qui projette un agent pour éteindre un petit feu.|A portable device that sprays an agent to put out a small fire.
ria|Robinet d'incendie armé|Fire hose reel|Dévidoir avec un tuyau relié en permanence à l'eau, utilisable par les occupants.|A hose reel permanently connected to water, usable by occupants.
colonne_s|Colonne sèche|Dry riser|Tuyau vertical vide que les pompiers alimentent pour avoir de l'eau aux étages.|An empty vertical pipe that firefighters charge to get water on upper floors.
desenfumage|Désenfumage|Smoke extraction|Évacuation des fumées pour garder la visibilité et permettre de sortir.|Removing smoke to keep visibility and allow escape.
degre|Degré coupe-feu|Fire resistance rating|Durée pendant laquelle un élément reste stable et arrête flammes et chaleur, par exemple CF 2 h.|The time an element stays stable and stops flames and heat, for example 2 hours.
""")
def incendie(s):
    s += ground(190, 540, 320) + R(214, 62, 292, 258, "#FFFFFF")
    for y in (148, 234):
        s += R(214, y - 5, 292, 10, CONC)
    s.rect("degre", 410, 62, 10, 258, "#9CA3AF")
    s.txt(415, 56, "CF 2 h", 13, INK, 700, "middle", "degre")
    for i, y in enumerate((320, 234)):
        s.line("encloisonne", 430, y - 6, 490, y - 86, "#4B5563", 5, "12 2")
    s.rect("porte_cf", 408, 182, 14, 47, "#B3261E")
    s.rect("issue", 214, 264, 14, 56, GREEN)
    s.arrow("issue", 250, 296, 194, 296, GREEN, 3.4, 11)
    s += PATH("M300,229 q-16,-18 0,-40 q2,14 12,18 q0,-16 10,-24 q-2,18 10,30 q4,8 -2,16 Z", "#B45309", 2, "#FBBF24")
    s += PATH("M292,180 q10,-22 30,-12 q18,-14 34,2", "#9CA3AF", 6)
    s.rect("detecteur", 258, 153, 24, 9, "#E5E7EB", INK, 1.6, 4)
    s.line("sprinkler", 234, 70, 396, 70, REBAR, 3)
    for x in (260, 360):
        s.line("sprinkler", x, 70, x, 82, REBAR, 4)
        for dx in (-12, 0, 12):
            s.line("sprinkler", x, 86, x + dx, 104, LOAD, 1.6, "3 3")
    s.rect("extincteur", 244, 110, 14, 30, REBAR, INK, 1.4, 5)
    s.circ("ria", 388, 202, 15, "#FCA5A5")
    s.path("ria", "M388,202 m-7,0 a7,7 0 1,0 14,0 a7,7 0 1,0 -14,0 M373,202 q-10,20 8,26", REBAR, 2)
    s.line("colonne_s", 498, 72, 498, 318, "#B45309", 6)
    s.line("colonne_s", 498, 290, 522, 290, "#B45309", 6)
    s.rect("desenfumage", 440, 52, 44, 10, "#E5E7EB")
    for x in (452, 472):
        s.arrow("desenfumage", x, 50, x, 20, "#6B7280", 3, 10)
    s.colonne("g", [("sprinkler", "Sprinkler", "Sprinkler", (260, 88)),
                    ("extincteur", "Extincteur", "Fire extinguisher", (248, 124)),
                    ("detecteur", "Détecteur de fumée", "Smoke detector", (264, 160)),
                    ("issue", "Issue de secours", "Emergency exit", (216, 280))], y0=50, pas=68)
    s.tag("ria", 290, 338, "Robinet d'incendie armé", "Fire hose reel", (376, 228), "middle")
    s.colonne("d", [("desenfumage", "Désenfumage", "Smoke extraction", (482, 56)),
                    ("degre", "Degré coupe-feu", "Fire resistance rating", (420, 110)),
                    ("encloisonne", "Escalier encloisonné", "Enclosed stair", (460, 188)),
                    ("porte_cf", "Porte coupe-feu", "Fire door", (420, 214)),
                    ("colonne_s", "Colonne sèche", "Dry riser", (520, 290))], y0=30, pas=70)


@scene(BAT, """
plan|Plan d'architecte|Floor plan|Vue de dessus d'un niveau coupé à environ 1 m au-dessus du sol.|A view from above of a floor cut about 1 m above its level.
coupe_d|Coupe verticale|Section drawing|Dessin d'un bâtiment comme s'il était tranché verticalement.|A drawing of a building as if it were sliced vertically.
elevation|Élévation|Elevation|Dessin d'une façade vue de face, sans perspective.|A straight on drawing of a face of a building, without perspective.
masse|Plan de masse|Site plan|Plan qui situe le bâtiment sur son terrain avec les accès et les limites.|A plan showing the building on its plot with access and boundaries.
coffrage_p|Plan de coffrage|Formwork drawing|Plan qui donne les formes et les dimensions des éléments en béton à coffrer.|A drawing giving the shapes and sizes of the concrete members to be formed.
ferraillage_p|Plan de ferraillage|Reinforcement drawing|Plan qui indique les aciers, leurs diamètres, leurs formes et leur position.|A drawing showing the bars, their sizes, shapes and positions.
nomenclature|Nomenclature|Bar bending schedule|Tableau qui liste chaque barre d'acier avec sa forme, sa longueur et sa quantité.|A table listing every steel bar with its shape, length and quantity.
cotation|Cotation|Dimensioning|Indication des dimensions sur un dessin.|The marking of sizes on a drawing.
echelle|Échelle|Scale|Rapport entre une longueur dessinée et la longueur réelle, par exemple 1/50.|The ratio between a drawn length and the real length, for example 1:50.
cartouche|Cartouche|Title block|Cadre d'un plan qui indique le projet, l'échelle, la date et l'auteur.|The box on a drawing giving the project, scale, date and author.
nord|Flèche du nord|North arrow|Symbole qui indique l'orientation d'un plan.|The symbol that shows the orientation of a plan.
legende_p|Légende|Legend|Liste qui explique les symboles et les hachures d'un plan.|The list explaining the symbols and hatching on a drawing.
""")
def plans(s):
    s.separations(4, 3)
    s.rect("plan", 54, 14, 72, 56, "#FFFFFF", INK, 4)
    s.line("plan", 92, 14, 92, 70, INK, 3)
    s.line("plan", 92, 44, 126, 44, INK, 2)
    s.poly("coupe_d", [(238, 34), (270, 14), (302, 34), (302, 72), (238, 72)], "#FFFFFF")
    s.line("coupe_d", 238, 52, 302, 52, INK, 5)
    s.line("coupe_d", 238, 34, 302, 34, INK, 3)
    s.rect("elevation", 418, 24, 64, 48, "#FFFFFF")
    for x, y in ((426, 32), (458, 32), (426, 54)):
        s.rect("elevation", x, y, 16, 12, GLASS)
    s.rect("elevation", 458, 52, 14, 20, WOOD)
    s.rect("masse", 590, 14, 100, 58, "#E4EFD8")
    s.rect("masse", 614, 30, 40, 26, "#D99A78")
    s += L(654, 43, 690, 43, MUTED, 6)
    for x in (48, 120):
        for y in (136, 182):
            s.rect("coffrage_p", x - 6, y - 6, 12, 12, "#4B5563")
    s.rect("coffrage_p", 54, 132, 60, 8, "#FFFFFF")
    s.rect("coffrage_p", 54, 178, 60, 8, "#FFFFFF")
    s.rect("ferraillage_p", 232, 132, 76, 52, "#FFFFFF")
    for y in (142, 174):
        s.line("ferraillage_p", 236, y, 304, y, ARMA, 2.6)
    for x in range(244, 306, 15):
        s.line("ferraillage_p", x, 138, x, 178, ARMA, 1.4)
    s.rect("nomenclature", 410, 132, 80, 56, "#FFFFFF")
    for y in (146, 160, 174):
        s.line("nomenclature", 410, y, 490, y, INK, 1.2)
    for x in (432, 468):
        s.line("nomenclature", x, 132, x, 188, INK, 1.2)
    s += R(600, 148, 80, 36, "#FFFFFF")
    s.dim("cotation", 600, 138, 680, 138, "3,50", 0, -5)
    s.rect("echelle", 46, 270, 22, 8, INK)
    s.rect("echelle", 68, 270, 22, 8, "#FFFFFF")
    s.rect("echelle", 90, 270, 22, 8, INK)
    s.txt(90, 264, "1/50", 17, INK, 700, "middle", "echelle")
    s.rect("cartouche", 224, 252, 96, 40, "#FFFFFF")
    s.line("cartouche", 224, 266, 320, 266, INK, 1.2)
    s.line("cartouche", 278, 266, 278, 292, INK, 1.2)
    s.poly("nord", [(450, 248), (464, 290), (450, 280), (436, 290)], "#4B5563")
    s.txt(474, 262, "N", 16, INK, 800, "start", "nord")
    for y, c in ((250, CONC), (266, BRICK), (282, SOIL)):
        s.rect("legende_p", 574, y, 24, 11, c)
        s.line("legende_p", 606, y + 6, 656, y + 6, MUTED, 3)
    for k, col, rang, fr, en in (
            ("plan", 0, 0, "Plan d'architecte", "Floor plan"), ("coupe_d", 1, 0, "Coupe verticale", "Section drawing"),
            ("elevation", 2, 0, "Élévation", "Elevation"), ("masse", 3, 0, "Plan de masse", "Site plan"),
            ("coffrage_p", 0, 1, "Plan de coffrage", "Formwork drawing"),
            ("ferraillage_p", 1, 1, "Plan de ferraillage", "Rebar drawing"),
            ("nomenclature", 2, 1, "Nomenclature", "Bar schedule"), ("cotation", 3, 1, "Cotation", "Dimensioning"),
            ("echelle", 0, 2, "Échelle", "Scale"), ("cartouche", 1, 2, "Cartouche", "Title block"),
            ("nord", 2, 2, "Flèche du nord", "North arrow"), ("legende_p", 3, 2, "Légende", "Legend")):
        s.tag(k, 90 + 180 * col, 92 + 120 * rang if rang < 2 else 326, fr, en, None, "middle")
