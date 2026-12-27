"""Routes, voiries et voies ferrées."""
from dessin import *

ROUTE = "Routes et voiries"


@scene(ROUTE, """
roulement|Couche de roulement|Wearing course|Couche supérieure de la chaussée, au contact des pneus. Elle apporte l'adhérence et l'étanchéité.|The top pavement layer in contact with tyres, giving grip and sealing.
accrochage|Couche d'accrochage|Tack coat|Fine couche d'émulsion de bitume qui colle deux couches d'enrobé.|A thin film of bitumen emulsion that bonds two asphalt layers.
liaison|Couche de liaison|Binder course|Couche sous la couche de roulement, qui transmet les efforts à la base.|The layer under the wearing course that passes stresses to the base.
base|Couche de base|Base course|Couche porteuse principale de la chaussée.|The main load bearing layer of the pavement.
fondation_ch|Couche de fondation|Subbase|Couche sous la base qui diffuse les charges vers le sol.|The layer under the base that spreads loads to the ground.
forme|Couche de forme|Capping layer|Couche qui améliore la portance du sol et permet aux engins de circuler.|A layer that improves ground bearing and lets plant drive on it.
plateforme|Plateforme support de chaussée|Road formation|Surface du sol préparé sur laquelle on construit la chaussée.|The prepared ground surface on which the pavement is built.
enrobe|Enrobé bitumineux|Asphalt concrete|Mélange de granulats et de bitume, chauffé puis compacté.|A hot mix of aggregates and bitumen, then compacted.
bitume|Bitume|Bitumen|Liant noir issu du pétrole, qui colle les granulats entre eux.|A black binder from petroleum that holds aggregates together.
souple|Chaussée souple|Flexible pavement|Chaussée en couches bitumineuses et granulaires, qui fléchit un peu sous le trafic.|A pavement of bituminous and granular layers that flexes a little under traffic.
rigide|Chaussée rigide|Rigid pavement|Chaussée en dalles de béton, qui répartit les charges sur une grande surface.|A concrete slab pavement that spreads loads over a wide area.
""")
def chaussee(s):
    for cles, y1, h, teinte in (("roulement enrobe bitume", 84, 24, "#374151"), ("liaison enrobe", 108, 30, "#6B7280"),
                                ("base", 138, 42, "#A8A29A"), ("fondation_ch", 180, 46, "#C4BDAF"),
                                ("forme", 226, 46, "#D9C7A0")):
        s.rect(f"{cles} souple", 226, y1, 206, h, teinte)
    for x in range(236, 430, 17):
        s += CIRC(x, 150, 5, "#8A847A") + CIRC(x + 8, 166, 4, "#8A847A") + CIRC(x, 196, 6, "#ABA394")
        s += CIRC(x + 9, 212, 5, "#ABA394")
    s += R(226, 272, 206, 62, SOIL, "none", 0)
    s.line("plateforme", 222, 272, 436, 272, "#7C5E2A", 3)
    s.line("accrochage bitume", 226, 108, 432, 108, "#111827", 3, "6 3")
    s += CIRC(300, 58, 26, "#1F2933") + CIRC(300, 58, 10, "#9CA3AF")
    s.rect("rigide", 556, 268, 130, 24, CONC)
    s.rect("rigide", 556, 292, 130, 20, "#C4BDAF")
    s += L(621, 268, 621, 292, INK, 2)
    s.colonne("g", [("roulement", "Couche de roulement", "Wearing course", (240, 96)),
                    ("accrochage", "Couche d'accrochage", "Tack coat", (232, 108)),
                    ("liaison", "Couche de liaison", "Binder course", (240, 124)),
                    ("base", "Couche de base", "Base course", (240, 158)),
                    ("fondation_ch", "Couche de fondation", "Subbase", (240, 204)),
                    ("forme", "Couche de forme", "Capping layer", (240, 250))], y0=40, pas=54)
    s.tag("enrobe", 706, 40, "Enrobé bitumineux", "Asphalt concrete", (420, 118), "end")
    s.tag("bitume", 706, 94, "Bitume", "Bitumen", (426, 94), "end")
    s.tag("souple", 706, 148, "Chaussée souple", "Flexible pavement", (428, 160), "end")
    s.tag("plateforme", 706, 210, "Plateforme support de chaussée", "Road formation", (434, 272), "end")
    s.tag("rigide", 621, 336, "Chaussée rigide", "Rigid pavement", None, "middle")


@scene(ROUTE, """
travers|Profil en travers|Cross section|Coupe de la route perpendiculaire à son axe, qui montre largeurs, pentes et talus.|A cut across the road showing widths, slopes and earthworks.
chaussee|Chaussée|Carriageway|Partie de la route aménagée pour la circulation des véhicules.|The part of the road built for vehicles.
voie|Voie de circulation|Traffic lane|Bande de chaussée pour une file de véhicules, souvent large de 3,50 m.|A strip of carriageway for one line of vehicles, often 3.5 m wide.
accotement|Accotement|Shoulder|Bande au bord de la chaussée, pour l'arrêt d'urgence et le soutien des couches.|The strip beside the carriageway for emergency stops and edge support.
tpc|Terre-plein central|Central reservation|Bande qui sépare les deux sens de circulation.|The strip separating the two directions of traffic.
devers|Dévers|Crossfall|Inclinaison transversale de la chaussée pour évacuer l'eau et équilibrer les virages.|The sideways tilt of the road that drains water and helps in bends.
deblai_t|Talus de déblai|Cut slope|Pente créée quand on creuse le terrain pour faire passer la route.|The slope formed where ground is cut away for the road.
remblai_t|Talus de remblai|Embankment slope|Pente du remblai rapporté pour porter la route.|The slope of the fill placed to carry the road.
fosse_r|Fossé latéral|Side ditch|Fossé au bord de la route qui recueille les eaux de pluie.|A ditch along the road that collects rainwater.
glissiere|Glissière de sécurité|Crash barrier|Barrière qui retient un véhicule sortant de sa trajectoire.|A barrier that restrains a vehicle leaving the road.
emprise|Emprise|Right of way|Surface totale de terrain occupée par la route et ses dépendances.|The total land taken up by the road and its works.
""")
def profil_travers(s):
    s += P([(20, 130), (80, 130), (150, 200), (170, 214), (190, 200), (570, 200), (646, 260), (700, 264),
            (700, 296), (20, 296)], "#D9C7A0" if not s.h("travers") else HL_BG, INK, 1.6)
    s += PATH("M20,126 L80,132 L360,186 L646,262", MUTED, 1.6, "none", "6 5")
    s.line("deblai_t", 80, 130, 150, 200, INK, 3)
    s.line("remblai_t", 570, 200, 646, 260, INK, 3)
    s.line("fosse_r", 150, 200, 170, 214, LOAD, 3)
    s.line("fosse_r", 170, 214, 190, 200, LOAD, 3)
    s.poly("chaussee devers", [(222, 200), (222, 192), (346, 184), (346, 200)], "#4B5563")
    s.poly("chaussee devers", [(374, 200), (374, 184), (514, 192), (514, 200)], "#4B5563")
    s.line("voie", 226, 188, 342, 181, "#3B82C4", 3)
    s.rect("accotement", 190, 192, 32, 8, "#C4BDAF")
    s.rect("accotement", 514, 192, 44, 8, "#C4BDAF")
    s.rect("tpc", 346, 178, 28, 22, GREEN)
    s.line("glissiere", 556, 168, 556, 198, "#374151", 4)
    s.rect("glissiere", 548, 170, 16, 10, STEEL)
    s.dim("emprise", 80, 314, 646, 314, "", 0, 0)
    for x in (80, 646):
        s += L(x, 268 if x > 300 else 132, x, 314, MUTED, 1, "3 4")
    s.tag("travers", 706, 30, "Profil en travers", "Cross section", None, "end")
    s.tag("chaussee", 300, 34, "Chaussée", "Carriageway", (300, 190), "middle")
    s.tag("voie", 250, 104, "Voie de circulation", "Traffic lane", (260, 186), "middle")
    s.tag("tpc", 440, 74, "Terre-plein central", "Central reservation", (362, 180), "middle")
    s.tag("glissiere", 706, 118, "Glissière de sécurité", "Crash barrier", (560, 174), "end")
    s.tag("remblai_t", 706, 178, "Talus de remblai", "Embankment slope", (608, 230), "end")
    s.tag("deblai_t", 14, 80, "Talus de déblai", "Cut slope", (112, 162))
    s.tag("fosse_r", 90, 250, "Fossé latéral", "Side ditch", (168, 213), "middle")
    s.tag("accotement", 240, 250, "Accotement", "Shoulder", (206, 196), "middle")
    s.tag("devers", 450, 250, "Dévers", "Crossfall", (450, 190), "middle")
    s.tag("emprise", 360, 336, "Emprise", "Right of way", None, "middle")


@scene(ROUTE, """
long|Profil en long|Longitudinal section|Coupe suivant l'axe de la route, qui montre les altitudes du terrain et du projet.|A cut along the road centreline showing ground and design levels.
tn|Terrain naturel|Existing ground|Surface du sol avant les travaux.|The ground surface before any works.
rouge|Ligne rouge|Design grade line|Ligne du projet sur le profil en long, qui donne les altitudes de la future route.|The design line on the long section giving the new road levels.
deblai|Déblai|Cut|Terre enlevée là où le projet passe sous le terrain naturel.|Soil removed where the design lies below the existing ground.
mouvement|Mouvement des terres|Earthmoving|Transport des terres des zones en déblai vers les zones en remblai.|Moving soil from cut areas to fill areas.
rampe|Rampe|Upgrade|Partie de route qui monte, avec une inclinaison exprimée en pourcentage.|A rising stretch of road, its steepness given as a percentage.
descente_r|Pente descendante|Downgrade|Partie de route qui descend dans le sens du parcours.|A falling stretch of road in the direction of travel.
convexe|Raccordement convexe|Crest curve|Courbe verticale qui relie deux inclinaisons au sommet d'une côte.|The vertical curve joining two grades at a summit.
concave|Raccordement concave|Sag curve|Courbe verticale qui relie deux inclinaisons à un point bas.|The vertical curve joining two grades at a low point.
pk|Point kilométrique|Chainage point|Distance mesurée le long de l'axe depuis l'origine, notée PK.|The distance along the centreline from the origin, written PK.
""")
def profil_long(s):
    s += P([(40, 190), (140, 116), (240, 170), (370, 256), (480, 176), (590, 122), (690, 150), (690, 280), (40, 280)],
           SOIL, "none", 0)
    if s.h("deblai"):
        s += P([(66, 171), (140, 116), (213, 155), (170, 160)], HL, ACCENT_DARK, 2)
        s += P([(527, 209), (590, 122), (668, 144), (668, 150)], HL, ACCENT_DARK, 2)
    s.path("tn long", "M40,190 L140,116 L240,170 L370,256 L480,176 L590,122 L690,150", "#7C5E2A", 2.4)
    s.path("rouge long", "M40,220 L170,160", REBAR, 3)
    s.path("rouge long", "M330,160 L420,202", REBAR, 3)
    s.path("rouge long", "M540,204 L690,140", REBAR, 3)
    s.path("rouge long convexe", "M170,160 Q250,123 330,160", REBAR, 3)
    s.path("rouge long concave", "M420,202 Q480,231 540,204", REBAR, 3)
    s.path("rampe", "M52,214 L152,168", LOAD, 3)
    s.path("descente_r", "M338,164 L412,198", LOAD, 3)
    s.path("mouvement", "M150,104 Q260,40 360,160", "#4B5563", 2.4, "none", "7 4")
    s.arrow("mouvement", 342, 140, 362, 164, "#4B5563", 2.4, 10)
    s.line("pk", 40, 290, 690, 290, INK, 1.6)
    for i, x in enumerate((40, 202, 365, 527, 690)):
        s.line("pk", x, 284, x, 296, INK, 2)
        s.txt(x, 309, f"PK {i // 2}+{(i % 2) * 500:03d}", 13, INK, 600,
              "start" if i == 0 else "end" if i == 4 else "middle", "pk")
    s.tag("long", 706, 30, "Profil en long", "Longitudinal section", None, "end")
    s.tag("mouvement", 260, 30, "Mouvement des terres", "Earthmoving", (257, 74), "middle")
    s.tag("tn", 14, 80, "Terrain naturel", "Existing ground", (100, 146))
    s.tag("deblai", 14, 140, "Déblai", "Cut", (128, 146))
    s.tag("rampe", 90, 252, "Rampe", "Upgrade", (100, 192), "middle")
    s.tag("convexe", 440, 84, "Raccordement convexe", "Crest curve", (262, 142), "middle")
    s.tag("descente_r", 300, 232, "Pente descendante", "Downgrade", (374, 180), "middle")
    s.tag("concave", 520, 252, "Raccordement concave", "Sag curve", (480, 218), "middle")
    s.tag("rouge", 706, 88, "Ligne rouge", "Design grade line", (640, 161), "end")
    s.tag("pk", 360, 336, "Point kilométrique", "Chainage point", None, "middle")


def roue(s, k, x, y, r=13):
    s.circ(k, x, y, r, "#374151")
    s += CIRC(x, y, max(3, r // 3), "#D1D5DB")


def chenille(s, k, x, y, w):
    s.rect(k, x, y, w, 22, "#374151", INK, 1.6, 11)
    for cx in range(x + 11, x + w - 8, 16):
        s += CIRC(cx, y + 11, 5.5, "#D1D5DB")


JAUNE = "#F2C14E"


@scene(ROUTE, """
pelle|Pelle hydraulique|Excavator|Engin à bras articulé et godet qui creuse et charge les terres.|A machine with a jointed arm and bucket that digs and loads soil.
bull|Bulldozer|Bulldozer|Tracteur à chenilles muni d'une lame qui pousse et étale les terres.|A tracked tractor with a blade that pushes and spreads soil.
chargeuse|Chargeuse|Wheel loader|Engin à large godet frontal qui reprend les matériaux et charge les camions.|A machine with a wide front bucket that picks up material and loads trucks.
niveleuse|Niveleuse|Motor grader|Engin à lame centrale qui règle les plateformes avec précision.|A machine with a central blade that trims surfaces accurately to level.
compacteur|Compacteur|Road roller|Engin qui serre les sols ou les enrobés avec un ou plusieurs cylindres lourds.|A machine that compacts soil or asphalt with one or more heavy drums.
camion|Camion-benne|Dump truck|Camion dont la benne bascule pour vider les matériaux.|A truck whose body tips to unload material.
finisseur|Finisseur|Asphalt paver|Engin qui étale l'enrobé en couche régulière avant le compactage.|A machine that lays asphalt in an even mat before rolling.
tractopelle|Tractopelle|Backhoe loader|Engin avec un godet chargeur à l'avant et une petite pelle à l'arrière.|A machine with a loader bucket in front and a digging arm behind.
""")
def engins(s):
    s.separations(4, 2)
    s += L(14, 118, 706, 118, MUTED, 1.4) + L(14, 298, 706, 298, MUTED, 1.4)
    chenille(s, "pelle", 30, 96, 84)
    s.rect("pelle", 36, 62, 56, 34, JAUNE, INK, 1.6, 4)
    s += R(68, 68, 18, 16, GLASS)
    s.line("pelle", 88, 74, 128, 30, "#B7791F", 9)
    s.line("pelle", 128, 30, 156, 80, "#B7791F", 7)
    s.poly("pelle", [(148, 76), (170, 82), (162, 102), (144, 96)], JAUNE)
    chenille(s, "bull", 204, 96, 90)
    s.rect("bull", 214, 70, 60, 26, JAUNE, INK, 1.6, 3)
    s.rect("bull", 222, 42, 30, 28, GLASS)
    s.poly("bull", [(300, 62), (312, 62), (320, 116), (304, 116)], "#9CA3AF")
    s.line("bull", 280, 88, 304, 98, "#B7791F", 6)
    s.rect("chargeuse", 390, 66, 66, 28, JAUNE, INK, 1.6, 3)
    s.rect("chargeuse", 396, 40, 30, 26, GLASS)
    s.line("chargeuse", 450, 72, 498, 92, "#B7791F", 8)
    s.poly("chargeuse", [(492, 74), (516, 80), (524, 112), (488, 106)], JAUNE)
    for x in (404, 448):
        roue(s, "chargeuse", x, 100, 17)
    s.rect("niveleuse", 556, 66, 140, 10, JAUNE)
    s.rect("niveleuse", 562, 44, 30, 26, GLASS)
    s.poly("niveleuse", [(612, 84), (656, 98), (652, 112), (608, 98)], "#9CA3AF")
    s.line("niveleuse", 626, 76, 630, 90, "#374151", 4)
    for x in (566, 594, 690):
        roue(s, "niveleuse", x, 104, 13)
    s.rect("compacteur", 40, 232, 72, 30, JAUNE, INK, 1.6, 4)
    s.rect("compacteur", 48, 204, 32, 28, GLASS)
    roue(s, "compacteur", 48, 276, 21)
    s.circ("compacteur", 120, 270, 28, "#9CA3AF")
    s += CIRC(120, 270, 7, "#374151")
    s.poly("camion", [(196, 224), (286, 206), (292, 252), (202, 260)], JAUNE)
    s.rect("camion", 296, 226, 44, 48, "#E5E7EB", INK, 1.6, 5)
    s += R(316, 232, 18, 18, GLASS)
    s.rect("camion", 196, 262, 112, 12, "#4B5563")
    for x in (214, 244, 318):
        roue(s, "camion", x, 284, 13)
    s.poly("finisseur", [(378, 224), (432, 224), (424, 270), (388, 270)], JAUNE)
    s.rect("finisseur", 432, 236, 52, 34, JAUNE)
    s.rect("finisseur", 448, 212, 26, 24, GLASS)
    chenille(s, "finisseur", 390, 272, 90)
    s.rect("finisseur", 488, 280, 30, 14, "#4B5563")
    s.rect("tractopelle", 580, 244, 66, 26, JAUNE, INK, 1.6, 3)
    s.rect("tractopelle", 588, 212, 34, 32, GLASS)
    s.line("tractopelle", 582, 250, 560, 214, "#B7791F", 6)
    s.line("tractopelle", 560, 214, 550, 270, "#B7791F", 5)
    s.poly("tractopelle", [(544, 266), (562, 270), (556, 286), (542, 282)], JAUNE)
    s.line("tractopelle", 644, 252, 672, 274, "#B7791F", 6)
    s.poly("tractopelle", [(664, 264), (690, 266), (696, 292), (668, 290)], JAUNE)
    roue(s, "tractopelle", 596, 276, 20)
    roue(s, "tractopelle", 648, 284, 13)
    for k, col, rang, fr, en in (
            ("pelle", 0, 0, "Pelle hydraulique", "Excavator"), ("bull", 1, 0, "Bulldozer", "Bulldozer"),
            ("chargeuse", 2, 0, "Chargeuse", "Wheel loader"), ("niveleuse", 3, 0, "Niveleuse", "Motor grader"),
            ("compacteur", 0, 1, "Compacteur", "Road roller"), ("camion", 1, 1, "Camion-benne", "Dump truck"),
            ("finisseur", 2, 1, "Finisseur", "Asphalt paver"), ("tractopelle", 3, 1, "Tractopelle", "Backhoe loader")):
        s.tag(k, 90 + 180 * col, 148 + 180 * rang, fr, en, None, "middle")


@scene(ROUTE, """
trottoir|Trottoir|Footway|Partie de la rue réservée aux piétons, surélevée par rapport à la chaussée.|The raised part of the street reserved for pedestrians.
bordure|Bordure de trottoir|Kerb|Élément en béton ou en pierre qui sépare le trottoir de la chaussée.|A concrete or stone unit separating the footway from the road.
caniveau|Caniveau|Road channel|Rigole le long de la bordure qui guide l'eau vers les avaloirs.|A channel along the kerb that guides water to the gullies.
avaloir|Avaloir|Road gully|Ouverture qui recueille l'eau de la chaussée vers le réseau enterré.|An inlet that takes road water down into the buried drains.
regard|Regard de visite|Manhole|Puits qui permet d'accéder à une canalisation pour l'entretien.|A shaft giving access to a buried pipe for maintenance.
tampon|Tampon de regard|Manhole cover|Couvercle en fonte qui ferme un regard au niveau de la chaussée.|The cast iron lid closing a manhole at road level.
lit_pose|Lit de pose|Pipe bedding|Couche de sable sous une canalisation qui l'appuie de façon régulière.|A sand layer under a pipe that supports it evenly.
grillage|Grillage avertisseur|Warning mesh|Bande de couleur enterrée au-dessus d'un réseau pour prévenir lors des fouilles.|A coloured mesh buried above a service to warn anyone digging.
tranchee|Tranchée|Trench|Fouille étroite et longue creusée pour poser une canalisation ou un câble.|A long narrow excavation dug to lay a pipe or cable.
""")
def voirie(s):
    s += R(150, 120, 420, 230, SOIL, "none", 0)
    s.rect("tranchee", 252, 140, 90, 200, "#EADBB7", "#8A7348", 1.4)
    s.rect("trottoir", 150, 92, 108, 28, "#D6D1C4")
    s.rect("bordure", 258, 86, 18, 54, CONC)
    s.rect("caniveau", 276, 118, 34, 14, "#9CA3AF")
    s.rect(None, 310, 112, 260, 20, "#4B5563")
    s.rect("avaloir", 280, 132, 26, 66, "#FFFFFF")
    s.line("avaloir", 280, 121, 306, 121, INK, 3, "4 2")
    s.line("grillage", 254, 258, 340, 258, "#15803D", 4, "8 4")
    s.rect("lit_pose", 254, 316, 86, 22, "#F5E1A4")
    s.circ("tranchee", 297, 298, 20, "#8A5A2B")
    s.rect("regard", 440, 132, 56, 180, "#FFFFFF", INK, 3)
    for y in range(156, 300, 24):
        s.line("regard", 442, y, 458, y, "#4B5563", 3)
    s.circ("regard", 468, 290, 16, "#8A5A2B")
    s.rect("tampon", 438, 106, 60, 12, "#1F2933", INK, 1.6, 3)
    s.colonne("g", [("trottoir", "Trottoir", "Footway", (190, 100)),
                    ("bordure", "Bordure de trottoir", "Kerb", (262, 100)),
                    ("tranchee", "Tranchée", "Trench", (262, 190)),
                    ("grillage", "Grillage avertisseur", "Warning mesh", (262, 258)),
                    ("lit_pose", "Lit de pose", "Pipe bedding", (262, 328))], y0=56, pas=66)
    s.tag("caniveau", 340, 56, "Caniveau", "Road channel", (298, 120), "middle")
    s.tag("tampon", 706, 60, "Tampon de regard", "Manhole cover", (490, 108), "end")
    s.tag("avaloir", 370, 168, "Avaloir", "Road gully", (306, 160))
    s.tag("regard", 706, 200, "Regard de visite", "Manhole", (494, 200), "end")


@scene(ROUTE, """
giratoire|Carrefour giratoire|Roundabout|Carrefour où les véhicules tournent dans un seul sens autour d'un îlot central.|A junction where vehicles go one way round a central island.
ilot|Îlot séparateur|Splitter island|Petit terre-plein qui sépare les sens de circulation à l'approche d'un carrefour.|A small island separating traffic streams at the approach to a junction.
passage|Passage piéton|Pedestrian crossing|Bandes peintes qui indiquent où les piétons traversent en priorité.|Painted stripes showing where pedestrians cross with priority.
cyclable|Piste cyclable|Cycle track|Voie réservée aux vélos, séparée des voitures.|A path reserved for bicycles, kept apart from cars.
ralentisseur|Ralentisseur|Speed hump|Bosse sur la chaussée qui oblige les véhicules à ralentir.|A raised hump in the road that forces vehicles to slow.
marquage|Marquage au sol|Road marking|Lignes et symboles peints sur la chaussée pour guider les usagers.|Lines and symbols painted on the road to guide users.
""")
def carrefour(s):
    s += R(0, 130, 720, 100, "#6B7280", "none", 0) + R(310, 0, 100, 360, "#6B7280", "none", 0)
    s += CIRC(360, 180, 108, "#6B7280", "none")
    s.circ("giratoire", 360, 180, 46, "#A7C58F", "#FFFFFF", 3)
    s.path("giratoire", "M360,104 A76,76 0 1,0 436,180", "#FFFFFF", 3, "none", "12 8")
    s.poly("ilot", [(346, 4), (374, 4), (362, 66), (358, 66)], "#E7E5DF")
    s.line("marquage", 0, 180, 236, 180, "#FFFFFF", 4, "20 14")
    s.line("marquage", 484, 180, 720, 180, "#FFFFFF", 4, "20 14")
    for y in range(136, 228, 18):
        s.rect("passage", 196, y, 44, 10, "#FFFFFF", "none", 0)
    s.rect("cyclable", 0, 232, 300, 24, "#B45340", "none", 0)
    for x in (60, 170):
        s += CIRC(x, 244, 6, "none", "#FFFFFF", 2) + CIRC(x + 18, 244, 6, "none", "#FFFFFF", 2)
        s += L(x, 244, x + 9, 238, "#FFFFFF", 2) + L(x + 9, 238, x + 18, 244, "#FFFFFF", 2)
    s.rect("ralentisseur", 590, 130, 26, 100, "#F2C14E", INK, 1.4, 6)
    for y in range(140, 222, 20):
        s += L(590, y + 12, 616, y, INK, 3)
    s.tag("giratoire", 130, 40, "Carrefour giratoire", "Roundabout", (326, 152), "middle")
    s.tag("ilot", 560, 40, "Îlot séparateur", "Splitter island", (368, 30), "middle")
    s.tag("passage", 90, 100, "Passage piéton", "Pedestrian crossing", (212, 140), "middle")
    s.tag("cyclable", 140, 310, "Piste cyclable", "Cycle track", (140, 252), "middle")
    s.tag("marquage", 530, 300, "Marquage au sol", "Road marking", (520, 182), "middle")
    s.tag("ralentisseur", 620, 90, "Ralentisseur", "Speed hump", (604, 134), "middle")


@scene(ROUTE, """
rail|Rail|Rail|Barre d'acier profilée sur laquelle roulent les trains.|The shaped steel bar on which trains run.
traverse_f|Traverse de voie ferrée|Railway sleeper|Pièce en béton ou en bois sous les rails, qui maintient leur écartement.|A concrete or timber piece under the rails that holds them to gauge.
ballast_v|Ballast|Ballast|Lit de pierres concassées qui cale les traverses et draine la voie.|A bed of crushed stone that holds the sleepers and drains the track.
sous_couche|Sous-couche ferroviaire|Subballast|Couche sous le ballast qui protège la plateforme de la voie.|A layer under the ballast that protects the track formation.
ecartement|Écartement des rails|Track gauge|Distance entre les faces intérieures des deux rails, 1,435 m en voie normale.|The distance between the inner faces of the rails, 1.435 m for standard gauge.
attache|Attache de rail|Rail fastening|Pièce élastique qui fixe le rail sur la traverse.|The spring clip that holds a rail to its sleeper.
catenaire|Caténaire|Overhead line|Câbles suspendus qui alimentent les trains en électricité.|Suspended wires that supply electric power to trains.
""")
def voie_ferree(s):
    s.poly("sous_couche", [(170, 296), (550, 296), (590, 326), (130, 326)], "#D9C7A0")
    s.poly("ballast_v", [(236, 240), (484, 240), (548, 296), (172, 296)], "#B8B2A6")
    for x in range(196, 530, 19):
        s += CIRC(x, 284, 6, "#A29C90") + CIRC(min(max(x + 9, 232), 490), 268, 5, "#A29C90")
    s.rect("traverse_f", 232, 226, 256, 28, CONC)
    for x in (288, 432):
        s.poly("rail", [(x - 17, 226), (x - 17, 219), (x - 5, 214), (x - 5, 190), (x - 11, 186), (x - 11, 174),
                        (x + 11, 174), (x + 11, 186), (x + 5, 190), (x + 5, 214), (x + 17, 219), (x + 17, 226)], STEEL)
        for dx in (-24, 24):
            s.rect("attache", x + dx - 6, 214, 12, 12, "#4B5563", INK, 1.4, 4)
    s.dim("ecartement", 299, 164, 421, 164, "1,435 m", 0, -8)
    s += L(580, 20, 580, 296, "#4B5563", 7) + L(580, 40, 350, 40, "#4B5563", 3)
    s.path("catenaire", "M200,56 Q360,34 520,56", "#1F2933", 2)
    s.line("catenaire", 200, 86, 520, 86, "#1F2933", 2.4)
    for x in (230, 300, 360, 420, 490):
        s.line("catenaire", x, 52 if 260 < x < 460 else 56, x, 86, "#1F2933", 1.2)
    s.tag("catenaire", 90, 60, "Caténaire", "Overhead line", (204, 86), "middle")
    s.colonne("g", [("rail", "Rail", "Rail", (279, 180)),
                    ("traverse_f", "Traverse de voie ferrée", "Railway sleeper", (240, 236)),
                    ("ballast_v", "Ballast", "Ballast", (220, 262))], y0=150, pas=56)
    s.tag("sous_couche", 14, 338, "Sous-couche ferroviaire", "Subballast", (260, 314))
    s.tag("ecartement", 706, 140, "Écartement des rails", "Track gauge", (422, 164), "end")
    s.tag("attache", 706, 216, "Attache de rail", "Rail fastening", (462, 220), "end")
