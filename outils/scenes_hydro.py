"""Hydraulique : barrages, écoulements, réseaux, hydrologie, ports."""
from dessin import *

HYD = "Hydraulique et environnement"


@scene(HYD, """
barrage|Barrage|Dam|Ouvrage construit en travers d'un cours d'eau pour retenir ou dériver l'eau.|A structure built across a river to hold back or divert water.
retenue|Retenue|Reservoir|Volume d'eau accumulé en amont d'un barrage.|The body of water stored upstream of a dam.
amont|Parement amont|Upstream face|Face d'un barrage en contact avec l'eau de la retenue.|The face of a dam in contact with the reservoir.
aval|Parement aval|Downstream face|Face d'un barrage du côté opposé à la retenue.|The face of a dam away from the reservoir.
deversoir|Déversoir|Spillway|Ouvrage qui laisse passer l'eau en excès pour que le barrage ne soit pas submergé.|A structure that passes surplus water so that the dam is never overtopped.
vidange|Vidange de fond|Bottom outlet|Conduite en bas du barrage qui permet de vider la retenue et de chasser les sédiments.|A pipe low in the dam that empties the reservoir and flushes out sediment.
prise|Prise d'eau|Water intake|Ouvrage qui puise l'eau de la retenue pour l'irrigation, l'eau potable ou l'électricité.|The structure that draws water from the reservoir for irrigation, supply or power.
injection|Voile d'injection|Grout curtain|Écran étanche créé sous le barrage en injectant un coulis dans le rocher.|A watertight screen under a dam made by grouting the rock.
dissipation|Bassin de dissipation|Stilling basin|Bassin au pied d'un déversoir qui casse l'énergie de l'eau pour éviter l'érosion.|A basin at the foot of a spillway that kills the water's energy to prevent erosion.
souspression|Sous-pression|Uplift pressure|Poussée de l'eau vers le haut sous un ouvrage, qui tend à le soulever.|The upward water pressure under a structure that tends to lift it.
""")
def barrage(s):
    s.rect("retenue", 40, 100, 252, 190, WATER, "none", 0)
    s += L(40, 100, 290, 100, LOAD, 2)
    s += R(40, 290, 640, 70, ROCK, "none", 0)
    s.poly("barrage", [(290, 74), (330, 74), (336, 110), (452, 290), (290, 290)], CONC)
    s.line("amont barrage", 290, 74, 290, 290, INK, 2.4)
    s.line("aval barrage", 336, 110, 452, 290, INK, 2.4)
    s.path("deversoir", "M286,92 Q312,70 338,96 L446,268", LOAD, 3.4)
    s.line("vidange", 250, 270, 476, 278, "#374151", 8)
    s.rect("prise", 250, 130, 30, 50, "#6B7280")
    for y in (138, 150, 162, 172):
        s += L(250, y, 280, y, PAPER, 1.6)
    s.path("dissipation", "M452,290 Q470,316 510,314 L556,314 L570,290 Z", INK, 1.8, "#A9D3EE")
    s.line("injection", 298, 292, 298, 356, "#4B5563", 6, "4 3")
    s.line("injection", 312, 292, 312, 356, "#4B5563", 6, "4 3")
    for x in (336, 366, 396, 426):
        s.arrow("souspression", x, 326 - (x - 336) // 5, x, 292, LOAD, 2.4, 9)
    s.tag("retenue", 14, 40, "Retenue", "Reservoir", (90, 130))
    s.tag("amont", 14, 196, "Parement amont", "Upstream face", (290, 222))
    s.tag("prise", 14, 134, "Prise d'eau", "Water intake", (252, 146))
    s.tag("vidange", 14, 262, "Vidange de fond", "Bottom outlet", (260, 270))
    s.tag("injection", 120, 328, "Voile d'injection", "Grout curtain", (297, 342))
    s.tag("barrage", 250, 30, "Barrage", "Dam", (316, 140), "middle")
    s.tag("deversoir", 706, 70, "Déversoir", "Spillway", (338, 96), "end")
    s.tag("aval", 706, 170, "Parement aval", "Downstream face", (404, 215), "end")
    s.tag("dissipation", 706, 252, "Bassin de dissipation", "Stilling basin", (540, 306), "end")
    s.tag("souspression", 706, 334, "Sous-pression", "Uplift pressure", (428, 300), "end")


@scene(HYD, """
poids_b|Barrage-poids|Gravity dam|Barrage massif qui résiste à la poussée de l'eau par son propre poids.|A massive dam that resists the water through its own weight.
voute|Barrage voûte|Arch dam|Barrage mince et courbe qui reporte la poussée de l'eau sur les rives.|A thin curved dam that passes the water load to the valley sides.
digue|Digue en terre|Earth embankment dam|Barrage ou levée fait de sols compactés.|A dam or bank made of compacted soils.
noyau|Noyau étanche|Impervious core|Partie centrale en argile d'une digue, qui bloque le passage de l'eau.|The central clay part of an embankment that blocks water.
forcee|Conduite forcée|Penstock|Conduite sous pression qui amène l'eau vers les turbines.|A pressure pipe that takes water down to the turbines.
turbine|Turbine hydraulique|Water turbine|Roue mise en rotation par l'eau pour produire de l'électricité.|A wheel spun by water to generate electricity.
""")
def types_barrages(s):
    s.separations(3, 2)
    s.rect(None, 24, 44, 70, 76, WATER, "none", 0)
    s.poly("poids_b", [(94, 30), (114, 30), (178, 120), (94, 120)], CONC)
    s.rect(None, 260, 20, 200, 104, WATER, "none", 0)
    s += P([(250, 16), (300, 16), (282, 124), (250, 124)], ROCK) + P([(470, 16), (420, 16), (438, 124), (470, 124)], ROCK)
    s.path("voute", "M296,38 Q360,112 424,38", "#A8A29A", 14)
    s.rect(None, 500, 50, 60, 70, WATER, "none", 0)
    s.poly("digue", [(500, 120), (586, 34), (614, 34), (700, 120)], "#D9C7A0")
    s.poly("noyau digue", [(590, 34), (610, 34), (626, 120), (574, 120)], "#C9906F")
    s.rect(None, 20, 196, 60, 34, WATER, "none", 0)
    s.line("forcee", 72, 222, 170, 290, "#475569", 13)
    s.rect(None, 170, 272, 46, 34, "#E5E7EB")
    s.circ("turbine", 360, 252, 46, "#E5E7EB")
    for i in range(8):
        a = i * math.pi / 4
        s.path("turbine", f"M360,252 q{round(30 * math.cos(a + 0.6))},{round(30 * math.sin(a + 0.6))} "
                          f"{round(40 * math.cos(a))},{round(40 * math.sin(a))}", "#475569", 3)
    s.circ("turbine", 360, 252, 9, "#475569")
    s.tag("poids_b", 120, 148, "Barrage-poids", "Gravity dam", None, "middle")
    s.tag("voute", 360, 148, "Barrage voûte", "Arch dam", None, "middle")
    s.tag("digue", 600, 148, "Digue en terre", "Embankment dam", None, "middle")
    s.tag("forcee", 120, 328, "Conduite forcée", "Penstock", None, "middle")
    s.tag("turbine", 360, 328, "Turbine hydraulique", "Water turbine", None, "middle")
    s.tag("noyau", 600, 300, "Noyau étanche", "Impervious core", None, "middle")
    s.poly("digue", [(516, 250), (582, 190), (618, 190), (684, 250)], "#D9C7A0")
    s.poly("noyau", [(590, 190), (610, 190), (622, 250), (578, 250)], "#C9906F")


@scene(HYD, """
canal|Canal|Open channel|Voie d'eau artificielle à ciel ouvert.|An artificial waterway open to the sky.
mouillee|Section mouillée|Wetted area|Aire de la section d'eau dans un canal ou une conduite.|The area of the water cross section in a channel or pipe.
perimetre|Périmètre mouillé|Wetted perimeter|Longueur de paroi en contact avec l'eau dans une section.|The length of boundary in contact with water in a section.
rayon|Rayon hydraulique|Hydraulic radius|Section mouillée divisée par le périmètre mouillé.|The wetted area divided by the wetted perimeter.
tirant_h|Tirant d'eau|Flow depth|Profondeur de l'eau dans un canal.|The depth of water in a channel.
revanche|Revanche|Freeboard|Marge de hauteur entre le plus haut niveau d'eau et le sommet de la berge.|The margin between the highest water level and the top of the bank.
miroir|Largeur au miroir|Top width|Largeur de la surface libre de l'eau.|The width of the free water surface.
libre|Écoulement à surface libre|Free surface flow|Écoulement dont la surface est en contact avec l'air.|Flow whose surface is open to the air.
charge_e|Écoulement en charge|Pressure flow|Écoulement qui remplit toute une conduite sous pression.|Flow that completely fills a pipe under pressure.
""")
def canal(s):
    s += P([(150, 90), (230, 90), (290, 250), (450, 250), (510, 90), (590, 90), (590, 300), (150, 300)], SOIL)
    s.line("canal", 230, 90, 290, 250, "#6B7280", 7)
    s.line("canal", 290, 250, 450, 250, "#6B7280", 7)
    s.line("canal", 450, 250, 510, 90, "#6B7280", 7)
    s.poly("mouillee rayon", [(252, 148), (488, 148), (450, 246), (290, 246)], WATER, "none", 0)
    s.line("libre miroir", 252, 148, 488, 148, LOAD, 2.4)
    s += P([(362, 134), (378, 134), (370, 147)], PAPER, LOAD)
    s.path("perimetre rayon", "M252,148 L290,246 L450,246 L488,148", REBAR, 2.6, "none", "8 4")
    s.dim("tirant_h", 370, 150, 370, 244, "h", 13, 5)
    s.dim("revanche", 530, 92, 530, 147, "r", 13, 5)
    s.dim("miroir", 254, 118, 486, 118, "B", 0, -6)
    s.circ("charge_e", 660, 270, 34, "#6B7280")
    s.circ("charge_e", 660, 270, 25, "#A9D3EE")
    s.tag("canal", 14, 70, "Canal", "Open channel", (234, 102))
    s.tag("mouillee", 14, 150, "Section mouillée", "Wetted area", (300, 184))
    s.tag("perimetre", 14, 220, "Périmètre mouillé", "Wetted perimeter", (268, 190))
    s.tag("rayon", 14, 320, "Rayon hydraulique", "Hydraulic radius", None)
    s.txt(190, 338, "R = S / P", 18, INK, 700, "start", "rayon")
    s.tag("miroir", 360, 40, "Largeur au miroir", "Top width", (360, 110), "middle")
    s.tag("revanche", 706, 70, "Revanche", "Freeboard", (532, 112), "end")
    s.tag("tirant_h", 706, 150, "Tirant d'eau", "Flow depth", (372, 196), "end")
    s.tag("libre", 440, 328, "Écoulement à surface libre", "Free surface flow", (430, 150), "middle")
    s.tag("charge_e", 706, 210, "Écoulement en charge", "Pressure flow", (668, 246), "end")


@scene(HYD, """
charge_h|Charge hydraulique|Hydraulic head|Énergie de l'eau exprimée en hauteur : altitude, pression et vitesse.|The energy of water expressed as a height: elevation, pressure and velocity.
perte|Perte de charge|Head loss|Énergie perdue par frottement, coudes et vannes le long d'une conduite.|Energy lost by friction, bends and valves along a pipe.
piezo_l|Ligne piézométrique|Hydraulic grade line|Ligne des niveaux que l'eau atteindrait dans des tubes verticaux piqués sur la conduite.|The line of levels water would reach in standpipes tapped into the pipe.
pompe|Pompe|Pump|Machine qui donne de l'énergie à l'eau pour la relever ou la mettre en pression.|A machine that gives water energy to lift or pressurise it.
hmt|Hauteur manométrique totale|Total dynamic head|Hauteur que la pompe doit fournir : dénivelée à franchir plus pertes de charge.|The head a pump must supply: the static lift plus the losses.
belier|Coup de bélier|Water hammer|Surpression brutale dans une conduite quand l'écoulement est arrêté trop vite.|A sharp pressure surge in a pipe when the flow is stopped too quickly.
clapet|Clapet anti-retour|Check valve|Appareil qui ne laisse passer l'eau que dans un sens.|A fitting that lets water pass one way only.
vanne|Vanne|Isolation valve|Appareil qui ouvre, ferme ou règle le passage de l'eau.|A fitting that opens, closes or throttles the flow.
ventouse|Ventouse hydraulique|Air release valve|Appareil aux points hauts d'une conduite pour évacuer l'air.|A fitting at high points of a pipeline that releases air.
cavitation|Cavitation|Cavitation|Bulles de vapeur formées à basse pression qui abîment les pompes en implosant.|Vapour bubbles formed at low pressure that damage pumps as they collapse.
""")
def pression(s):
    s.rect(None, 30, 230, 90, 70, WATER)
    s.rect(None, 600, 70, 90, 70, WATER)
    s.path(None, "M120,284 H200", "#475569", 10)
    s.path(None, "M250,284 H470 L540,130 H600", "#475569", 10)
    s.circ("pompe", 225, 282, 27, "#D1D5DB")
    s.poly("pompe", [(216, 268), (240, 282), (216, 296)], "#475569")
    s.line("piezo_l", 250, 104, 600, 70, LOAD, 2.6, "9 5")
    s.dim("charge_h", 326, 98, 326, 282)
    s.dim("hmt", 576, 72, 576, 230, "H", -14, 5)
    s += L(120, 230, 576, 230, MUTED, 1.2, "4 4")
    s.dim("perte", 260, 70, 260, 104, "ΔH", 18, 4)
    s += L(252, 70, 600, 70, MUTED, 1.2, "4 4")
    s.poly("clapet", [(290, 272), (290, 296), (306, 284)], "#B3261E")
    s.line("clapet", 308, 270, 308, 298, "#B3261E", 4)
    s.poly("vanne", [(346, 272), (366, 284), (346, 296)], "#FFFFFF")
    s.poly("vanne", [(386, 272), (366, 284), (386, 296)], "#FFFFFF")
    s.line("vanne", 366, 284, 366, 258, INK, 3)
    s.line("ventouse", 560, 130, 560, 112, "#475569", 5)
    s.circ("ventouse", 560, 106, 9, "#FFFFFF")
    for dx, dy, r in ((0, 0, 6), (12, -5, 4), (10, 7, 3)):
        s.circ("cavitation", 190 + dx, 284 + dy, r, "#FFFFFF")
    s.path("belier", "M420,262 l10,-16 6,12 10,-20 6,14 12,-8", "#B3261E", 2.6)
    s.tag("charge_h", 14, 176, "Charge hydraulique", "Hydraulic head", (326, 178))
    s.tag("cavitation", 14, 336, "Cavitation", "Cavitation", (188, 290))
    s.tag("pompe", 150, 222, "Pompe", "Pump", (222, 258), "middle")
    s.tag("piezo_l", 420, 36, "Ligne piézométrique", "Hydraulic grade line", (420, 88), "middle")
    s.tag("perte", 150, 70, "Perte de charge", "Head loss", (258, 88), "middle")
    s.tag("clapet", 292, 336, "Clapet anti-retour", "Check valve", (298, 290), "middle")
    s.tag("vanne", 434, 336, "Vanne", "Isolation valve", (366, 292), "middle")
    s.tag("belier", 424, 176, "Coup de bélier", "Water hammer", (432, 240), "middle")
    s.tag("ventouse", 706, 176, "Ventouse hydraulique", "Air release valve", (562, 112), "end")
    s.tag("hmt", 706, 290, "Hauteur manométrique totale", "Total dynamic head", (577, 196), "end")


@scene(HYD, """
captage|Captage|Water catchment|Ouvrage qui prélève l'eau d'une source, d'une rivière ou d'une nappe.|Works that take water from a spring, river or aquifer.
forage_e|Forage d'eau|Water borehole|Puits étroit et profond foré pour pomper l'eau d'une nappe.|A narrow deep well drilled to pump water from an aquifer.
traitement|Station de traitement|Water treatment plant|Installation qui rend l'eau brute potable.|The plant that turns raw water into drinking water.
pompage|Station de pompage|Pumping station|Local qui abrite les pompes qui refoulent l'eau.|The building housing the pumps that push the water on.
chateau|Château d'eau|Water tower|Réservoir surélevé qui stocke l'eau et donne la pression au réseau.|A raised tank that stores water and gives the network its pressure.
distribution|Réseau de distribution|Distribution network|Ensemble des conduites qui amènent l'eau aux usagers.|The pipes that bring water to the users.
branchement|Branchement|Service connection|Petite conduite qui relie un bâtiment au réseau public.|The small pipe linking a building to the public main.
incendie_p|Poteau d'incendie|Fire hydrant|Prise d'eau sur le réseau réservée aux pompiers.|A water point on the network reserved for firefighters.
""")
def adduction(s):
    s += R(0, 250, 720, 110, SOIL, "none", 0) + L(0, 250, 720, 250, INK, 2)
    s.rect("captage", 40, 226, 46, 24, CONC)
    s += PATH("M0,238 q10,-8 20,0 t20,0", LOAD, 2.4)
    s.line("forage_e", 130, 232, 130, 340, "#475569", 9)
    s += R(96, 318, 90, 34, WATER, "none", 0)
    s.line("forage_e", 130, 232, 130, 340, "#475569", 7)
    s.rect("traitement", 190, 196, 76, 54, "#E5E7EB")
    for x in (198, 232):
        s.rect("traitement", x, 210, 26, 30, WATER)
    s.rect("pompage", 300, 208, 54, 42, "#D99A78")
    s.poly("pompage", [(294, 208), (327, 184), (360, 208)], "#8A5A2B")
    s.circ("pompage", 327, 232, 10, "#FFFFFF")
    s.line("chateau", 418, 130, 418, 250, "#9CA3AF", 14)
    s.poly("chateau", [(386, 80), (450, 80), (436, 132), (400, 132)], CONC)
    for x1, x2 in ((86, 190), (266, 300), (354, 412)):
        s += L(x1, 240, x2, 240, "#475569", 5)
    s += L(410, 126, 410, 270, "#475569", 4)
    s.line("distribution", 410, 270, 690, 270, LOAD, 7)
    for x in (490, 640):
        s += R(x, 188, 50, 62, "#FFFFFF") + P([(x - 6, 188), (x + 25, 162), (x + 56, 188)], "#D99A78")
    s.line("branchement", 515, 270, 515, 244, LOAD, 4)
    s.line("branchement", 665, 270, 665, 244, LOAD, 4)
    s.rect("incendie_p", 576, 222, 16, 28, "#B3261E", INK, 1.6, 5)
    s.line("incendie_p", 584, 250, 584, 270, LOAD, 4)
    s.tag("captage", 14, 152, "Captage", "Water catchment", (62, 228))
    s.tag("traitement", 228, 110, "Station de traitement", "Treatment plant", (228, 198), "middle")
    s.tag("pompage", 327, 40, "Station de pompage", "Pumping station", (327, 188), "middle")
    s.tag("chateau", 500, 60, "Château d'eau", "Water tower", (442, 98))
    s.tag("forage_e", 14, 316, "Forage d'eau", "Water borehole", (128, 300))
    s.tag("distribution", 360, 318, "Réseau de distribution", "Distribution network", (450, 272), "middle")
    s.tag("branchement", 560, 336, "Branchement", "Service connection", (515, 262), "middle")
    s.tag("incendie_p", 706, 124, "Poteau d'incendie", "Fire hydrant", (586, 222), "end")


@scene(HYD, """
coag|Coagulation et floculation|Coagulation flocculation|Ajout de réactifs qui rassemblent les fines particules de l'eau en flocons.|Adding chemicals that gather the fine particles in water into flocs.
decant|Décantation|Settling|Repos de l'eau qui laisse les flocons tomber au fond du bassin.|Letting the water rest so that the flocs sink to the bottom.
filtr|Filtration|Filtration|Passage de l'eau à travers du sable ou une membrane qui retient les particules.|Passing water through sand or a membrane that traps particles.
chlor|Chloration|Chlorination|Ajout de chlore pour éliminer les microbes et protéger l'eau dans le réseau.|Adding chlorine to kill germs and keep water safe in the network.
degrillage|Dégrillage|Screening|Première étape du traitement des eaux usées, qui retient les gros déchets sur des grilles.|The first step of wastewater treatment, catching large debris on screens.
boues|Boues activées|Activated sludge|Procédé où des bactéries dégradent la pollution dans un bassin aéré.|A process in which bacteria break down pollution in an aerated tank.
clarif|Clarificateur|Clarifier|Bassin qui sépare l'eau traitée des boues par décantation.|A tank that separates treated water from sludge by settling.
fosse_s|Fosse septique|Septic tank|Cuve enterrée qui prétraite les eaux usées d'une maison non raccordée.|A buried tank that pretreats wastewater from a house off the sewer.
""")
def traitements(s):
    s.separations(4, 2)
    s.rect("coag", 40, 40, 100, 70, WATER)
    s += L(90, 18, 90, 84, INK, 3) + L(72, 84, 108, 84, INK, 6)
    for x, y in ((56, 60), (120, 56), (66, 96), (122, 92), (100, 68)):
        s.circ("coag", x, y, 5, "#8A5A2B")
    s.poly("decant", [(216, 40), (324, 40), (324, 96), (270, 114), (216, 96)], WATER)
    for x, y in ((236, 92), (250, 100), (266, 106), (284, 100), (300, 92), (270, 82)):
        s.circ("decant", x, y, 5, "#8A5A2B")
    s.rect("filtr", 414, 24, 76, 92, WATER)
    s.rect("filtr", 414, 60, 76, 30, "#E9D9B4")
    s.rect("filtr", 414, 90, 76, 26, "#B8B2A6")
    s.arrow("filtr", 452, 28, 452, 56, LOAD, 2.6, 9)
    s.rect("chlor", 590, 64, 100, 50, WATER)
    s.rect("chlor", 618, 20, 44, 26, "#D9F99D")
    for y in (52, 60, 70):
        s.path("chlor", f"M640,{y - 4} q-4,6 0,8 q4,-2 0,-8 Z", LOAD, 1.4, "#A9D3EE")
    s.txt(640, 38, "Cl₂", 14, INK, 700, "middle", "chlor")
    s.rect(None, 30, 226, 120, 66, WATER)
    for x in range(80, 110, 9):
        s.line("degrillage", x, 208, x - 14, 290, "#374151", 4)
    for x, y in ((54, 244), (66, 266), (48, 278)):
        s += R(x, y, 10, 7, "#8A5A2B")
    s.rect("boues", 212, 230, 116, 62, "#D9C7A0")
    s += L(218, 286, 322, 286, INK, 3)
    for x in (232, 254, 276, 298, 312):
        s.circ("boues", x, 272, 3.5, "#FFFFFF")
        s.circ("boues", x + 6, 254, 3, "#FFFFFF")
    s.poly("clarif", [(396, 226), (524, 226), (524, 254), (460, 294), (396, 254)], WATER)
    s.line("clarif", 460, 214, 460, 260, "#475569", 6)
    s += R(560, 210, 150, 22, SOIL, "none", 0) + L(560, 210, 710, 210, INK, 2)
    s.rect("fosse_s", 576, 232, 116, 62, "#E5E7EB")
    s += R(580, 250, 108, 40, "#C9B99A", "none", 0) + L(634, 232, 634, 276, INK, 2.4)
    s += L(560, 242, 580, 242, "#8A5A2B", 5) + L(688, 246, 712, 246, "#8A5A2B", 5)
    for i, (k, fr, en) in enumerate((("coag", "Coagulation", "and flocculation"), ("decant", "Décantation", "Settling"),
                                     ("filtr", "Filtration", "Filtration"), ("chlor", "Chloration", "Chlorination"),
                                     ("degrillage", "Dégrillage", "Screening"), ("boues", "Boues activées", "Activated sludge"),
                                     ("clarif", "Clarificateur", "Clarifier"), ("fosse_s", "Fosse septique", "Septic tank"))):
        s.tag(k, 90 + 180 * (i % 4), 148 + 180 * (i // 4), fr, en, None, "middle")


@scene(HYD, """
separatif|Réseau séparatif|Separate sewer system|Réseau qui transporte les eaux usées et les eaux de pluie dans deux conduites différentes.|A system carrying foul water and storm water in two separate pipes.
unitaire|Réseau unitaire|Combined sewer|Réseau où les eaux usées et les eaux de pluie circulent dans la même conduite.|A system where foul water and storm water share one pipe.
eu|Eaux usées|Wastewater|Eaux salies par les usages domestiques ou industriels.|Water fouled by domestic or industrial use.
ep|Eaux pluviales|Stormwater|Eaux de pluie qui ruissellent sur les toits et les rues.|Rainwater running off roofs and streets.
collecteur|Collecteur|Trunk sewer|Grosse canalisation qui reçoit les eaux de plusieurs réseaux.|A large pipe receiving the flow of several sewers.
orage|Déversoir d'orage|Storm overflow|Ouvrage qui rejette une partie de l'eau par forte pluie pour ne pas saturer le réseau.|A structure that spills part of the flow in heavy rain to avoid overloading.
step|Station d'épuration|Wastewater treatment plant|Installation qui nettoie les eaux usées avant leur rejet dans la nature.|The plant that cleans wastewater before it goes back to nature.
exutoire|Exutoire|Outfall|Point où les eaux sont rejetées dans le milieu naturel.|The point where water is discharged into the natural environment.
retention|Bassin de rétention|Retention basin|Bassin qui stocke l'eau de pluie et la restitue lentement.|A basin that stores storm water and releases it slowly.
""")
def assainissement(s):
    s += R(0, 120, 720, 240, SOIL, "none", 0) + L(0, 120, 640, 120, INK, 2)
    s.rect(None, 70, 58, 60, 62, "#FFFFFF")
    s += P([(62, 58), (100, 28), (138, 58)], "#D99A78")
    s.line("eu separatif", 100, 120, 100, 188, "#8A5A2B", 6)
    s.line("eu separatif", 100, 188, 300, 196, "#8A5A2B", 9)
    s.line("ep separatif", 124, 58, 124, 150, LOAD, 4)
    s.line("ep separatif", 124, 150, 300, 154, LOAD, 9)
    s.rect(None, 70, 250, 46, 24, "#FFFFFF")
    s.line("unitaire", 93, 274, 93, 292, "#6B5B95", 6)
    s.line("unitaire", 93, 292, 300, 300, "#6B5B95", 11)
    s.line("collecteur", 300, 196, 380, 232, "#475569", 13)
    s.line("collecteur", 300, 300, 380, 232, "#475569", 13)
    s.line("collecteur", 380, 232, 490, 236, "#475569", 15)
    s.rect("orage", 392, 218, 30, 30, "#D1D5DB")
    s.path("orage", "M408,218 V188 H640", LOAD, 3.4, "none", "7 4")
    s.rect("step", 490, 196, 92, 56, "#E5E7EB")
    for x in (500, 544):
        s.circ("step", x + 14, 224, 16, WATER)
    s.line("exutoire", 582, 238, 652, 246, "#475569", 9)
    s += P([(640, 120), (720, 120), (720, 300), (668, 268)], WATER, "none", 0)
    s.line("ep separatif", 300, 154, 440, 90, LOAD, 6)
    s.poly("retention", [(440, 74), (560, 74), (540, 116), (460, 116)], WATER)
    s.tag("ep", 180, 40, "Eaux pluviales", "Stormwater", (126, 82), "middle")
    s.tag("eu", 14, 166, "Eaux usées", "Wastewater", (200, 192))
    s.tag("separatif", 300, 100, "Réseau séparatif", "Separate system", (240, 154), "middle")
    s.tag("unitaire", 180, 336, "Réseau unitaire", "Combined sewer", (190, 296), "middle")
    s.tag("collecteur", 420, 336, "Collecteur", "Trunk sewer", (366, 244), "middle")
    s.tag("retention", 500, 34, "Bassin de rétention", "Retention basin", (500, 80), "middle")
    s.tag("orage", 420, 286, "Déversoir d'orage", "Storm overflow", (408, 246), "middle")
    s.tag("step", 604, 312, "Station d'épuration", "Treatment plant", (536, 250), "middle")
    s.tag("exutoire", 706, 170, "Exutoire", "Outfall", (648, 244), "end")


@scene(HYD, """
bv|Bassin versant|Catchment area|Territoire dont toutes les eaux s'écoulent vers un même point.|The area of land from which all water drains to one point.
partage|Ligne de partage des eaux|Watershed divide|Crête qui sépare deux bassins versants.|The ridge line separating two catchments.
pluie|Précipitations|Precipitation|Eau qui tombe de l'atmosphère sous forme de pluie ou de neige.|Water falling from the atmosphere as rain or snow.
ruiss|Ruissellement|Surface runoff|Eau qui s'écoule à la surface du sol après la pluie.|Water flowing over the ground surface after rain.
infil|Infiltration|Infiltration|Pénétration de l'eau dans le sol.|Water soaking into the ground.
evapo|Évapotranspiration|Evapotranspiration|Eau qui retourne à l'atmosphère depuis le sol et les plantes.|Water returning to the air from soil and plants.
aquifere|Aquifère|Aquifer|Couche de terrain perméable qui contient et laisse circuler l'eau souterraine.|A permeable layer that holds ground water and lets it flow.
hydrog|Hydrogramme de crue|Flood hydrograph|Courbe du débit d'un cours d'eau en fonction du temps pendant une crue.|A graph of river discharge against time during a flood.
pointe|Débit de pointe|Peak discharge|Plus grand débit atteint pendant une crue.|The highest flow reached during a flood.
retour|Période de retour|Return period|Durée moyenne entre deux événements d'une même intensité, par exemple 100 ans.|The average time between events of a given size, for example 100 years.
""")
def hydrologie(s):
    s.poly("bv", [(14, 150), (90, 96), (180, 190), (260, 226), (360, 150), (434, 120), (434, 272), (14, 272)], "#C9D9B0")
    s.rect("aquifere", 14, 272, 420, 40, WATER)
    s += R(14, 312, 420, 40, ROCK, "none", 0)
    s.circ("partage", 90, 96, 7, "#B3261E")
    s.circ("partage", 434, 120, 7, "#B3261E")
    s += PATH("M178,96 q-24,-6 -16,-24 q4,-20 30,-14 q10,-20 36,-10 q28,-6 26,18 q22,6 10,26 q-6,8 -20,4 Z",
              INK, 1.4, "#DCEAF5")
    for x in (186, 210, 234):
        s.line("pluie", x, 108, x - 8, 140, LOAD, 3, "7 5")
    s.arrow("ruiss", 112, 122, 176, 186, LOAD, 3, 11)
    s.arrow("infil", 300, 206, 300, 268, LOAD, 3, 11)
    for x in (366, 392):
        s.arrow("evapo", x, 134, x, 92, "#D97706", 3, 11)
    s.arrow("aquifere", 130, 292, 240, 292, LOAD, 3, 11)
    s.tag("bv", 14, 30, "Bassin versant", "Catchment area", (60, 140))
    s.tag("pluie", 230, 30, "Précipitations", "Precipitation", (206, 112), "middle")
    s.tag("evapo", 390, 30, "Évapotranspiration", "Evapotranspiration", (380, 96), "middle")
    s.tag("ruiss", 190, 158, "Ruissellement", "Surface runoff", (150, 160))
    s.tag("infil", 320, 240, "Infiltration", "Infiltration", (300, 236))
    s.tag("aquifere", 14, 326, "Aquifère", "Aquifer", (60, 290))
    s.tag("partage", 14, 240, "Ligne de partage des eaux", "Watershed divide", (90, 96))
    s += L(478, 280, 708, 280, INK, 1.6) + L(478, 280, 478, 96, INK, 1.6)
    s.path("hydrog", "M482,270 C520,266 530,130 560,126 S610,250 704,268", LOAD, 3)
    s.circ("pointe", 560, 126, 7, "#B3261E")
    s.txt(486, 90, "Q", 14, INK, 700)
    s.txt(704, 298, "t", 14, INK, 700, "end")
    s.tag("hydrog", 592, 316, "Hydrogramme de crue", "Flood hydrograph", (640, 252), "middle")
    s.tag("pointe", 706, 108, "Débit de pointe", "Peak discharge", (564, 128), "end")
    s.tag("retour", 706, 30, "Période de retour", "Return period", None, "end")
    s.txt(600, 76, "T = 100 ans", 15, INK, 700, "middle", "retour")


@scene(HYD, """
quai|Quai|Quay|Ouvrage le long duquel un navire s'amarre pour charger et décharger.|The structure a ship moors along to load and unload.
brise|Digue brise-lames|Breakwater|Ouvrage en mer qui protège un port contre la houle.|A structure in the sea that shelters a harbour from waves.
carapace|Carapace|Armour layer|Couche extérieure de gros blocs d'une digue, qui résiste aux vagues.|The outer layer of large blocks of a breakwater that resists waves.
tetrapode|Tétrapode|Tetrapod|Bloc en béton à quatre branches qui s'imbrique avec les autres et dissipe l'énergie des vagues.|A four legged concrete unit that interlocks and soaks up wave energy.
houle|Houle|Swell|Ondulation régulière de la mer formée au large par le vent.|Regular sea waves generated far offshore by the wind.
maree|Marnage|Tidal range|Différence de niveau entre la marée haute et la marée basse.|The difference in level between high tide and low tide.
bollard|Bollard|Mooring bollard|Borne solide sur un quai à laquelle on attache les amarres.|A strong post on a quay for tying up mooring lines.
defense|Défense de quai|Fender|Tampon en caoutchouc qui protège le quai et la coque du navire.|A rubber buffer that protects the quay and the ship's hull.
caisson_q|Caisson en béton|Concrete caisson|Grand élément creux remorqué puis échoué pour former un quai ou une digue.|A large hollow unit floated into place and sunk to form a quay or breakwater.
dragage|Dragage|Dredging|Enlèvement des sédiments au fond de l'eau pour obtenir la profondeur voulue.|Removing sediment from the bed to reach the required depth.
tirant_n|Tirant d'eau d'un navire|Ship draught|Profondeur de la partie immergée d'un navire.|The depth of a ship below the waterline.
""")
def port(s):
    s += R(0, 140, 720, 220, WATER, "none", 0) + R(0, 310, 720, 50, SOIL, "none", 0)
    s += PATH("M0,140 q15,-10 30,0 t30,0 t30,0 t30,0", LOAD, 2)
    s.path("houle", "M0,140 q15,-12 30,0 t30,0 t30,0 t30,0", LOAD, 2.6)
    s.poly("brise", [(96, 310), (146, 110), (188, 110), (236, 310)], "#B8B2A6")
    s.line("carapace brise", 98, 302, 147, 112, "#4B5563", 9, "14 6")
    for x, y in ((106, 268), (118, 222), (130, 176), (142, 132)):
        for dx, dy in ((0, -13), (-12, 8), (12, 8), (3, 2)):
            s.line("tetrapode", x - 8, y, x - 8 + dx, y + dy, "#475569", 6, None, "round")
    s.rect("caisson_q quai", 540, 112, 130, 198, CONC)
    for y in (132, 190, 248):
        s.rect("caisson_q", 558, y, 94, 48, "#E9D9B4")
    s += R(670, 112, 50, 198, "#D9C7A0")
    s.rect("quai", 536, 100, 184, 14, "#6B7280")
    s.rect("bollard", 556, 82, 16, 18, "#1F2933", INK, 1.6, 4)
    for y in (134, 178):
        s.rect("defense", 526, y, 14, 30, "#1F2933", INK, 1.6, 5)
    s.poly(None, [(300, 96), (500, 96), (522, 120), (510, 216), (322, 216), (300, 180)], "#94A3B8")
    s += R(350, 58, 60, 38, "#E5E7EB") + L(524, 120, 564, 88, "#8A5A2B", 2)
    s += L(300, 140, 524, 140, LOAD, 2.4)
    s.dim("tirant_n", 450, 142, 450, 214, "", 0, 0)
    s.dim("maree", 268, 122, 268, 160, "", 0, 0)
    s += L(252, 122, 300, 122, MUTED, 1.4, "4 3") + L(252, 160, 300, 160, MUTED, 1.4, "4 3")
    s.path("dragage", "M270,310 Q400,344 530,310", "#7C5E2A", 3, "none", "8 5")
    s.arrow("dragage", 400, 318, 400, 350, "#7C5E2A", 3, 10)
    s.tag("houle", 14, 80, "Houle", "Swell", (46, 132))
    s.tag("brise", 14, 30, "Digue brise-lames", "Breakwater", (160, 112))
    s.tag("carapace", 14, 190, "Carapace", "Armour layer", (118, 225))
    s.tag("tetrapode", 14, 262, "Tétrapode", "Tetrapod", (110, 222))
    s.tag("maree", 268, 40, "Marnage", "Tidal range", (268, 126), "middle")
    s.tag("tirant_n", 380, 250, "Tirant d'eau d'un navire", "Ship draught", (448, 196), "middle")
    s.tag("bollard", 590, 40, "Bollard", "Mooring bollard", (564, 84), "middle")
    s.tag("defense", 470, 296, "Défense de quai", "Fender", (530, 196), "middle")
    s.tag("quai", 706, 40, "Quai", "Quay", (690, 102), "end")
    s.tag("caisson_q", 706, 270, "Caisson en béton", "Concrete caisson", (640, 232), "end")
    s.tag("dragage", 260, 336, "Dragage", "Dredging", (340, 324), "middle")
