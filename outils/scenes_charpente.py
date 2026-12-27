"""Charpente métallique."""
from dessin import *

CM = "Charpente métallique"
ACIER = "#475569"
GRIS = "#94A3B8"


def profil_i(cx, cy, b, h, tf, tw):
    g, d, ht, bs, a, c = cx - b / 2, cx + b / 2, cy - h / 2, cy + h / 2, cx - tw / 2, cx + tw / 2
    return [(g, ht), (d, ht), (d, ht + tf), (c, ht + tf), (c, bs - tf), (d, bs - tf), (d, bs), (g, bs),
            (g, bs - tf), (a, bs - tf), (a, ht + tf), (g, ht + tf)]


def grille(s, items):
    for i, (k, fr, en) in enumerate(items):
        s.tag(k, 90 + 180 * (i % 4), 148 + 180 * (i // 4), fr, en, None, "middle")


@scene(CM, """
jarret|Jarret|Haunch|Renfort triangulaire à la jonction du poteau et de la traverse d'un portique, là où le moment est le plus fort.|A triangular stiffening at the column and rafter joint of a portal frame, where the moment is largest.
potelet|Potelet|Gable post|Poteau secondaire placé en pignon qui porte les lisses et reprend l'effort du vent.|A secondary post in a gable wall that carries the side rails and resists wind.
pied|Pied de poteau|Column base|Assemblage entre la base d'un poteau métallique et sa fondation.|The connection between the base of a steel column and its foundation.
platine|Platine d'assise|Base plate|Plaque d'acier soudée sous un poteau qui répartit l'effort sur le béton.|A steel plate welded under a column to spread the load onto the concrete.
tige|Tige d'ancrage|Anchor rod|Tige filetée scellée dans le béton qui maintient la platine du poteau.|A threaded rod cast into concrete that holds down the column base plate.
beche_pp|Bêche de pied de poteau|Base shear key|Tronçon de profilé soudé sous la platine et noyé dans le béton pour transmettre l'effort horizontal.|A short stub welded under the base plate and set in the concrete to transfer horizontal force.
cheneau|Chéneau|Eaves gutter|Conduit en bas de toiture qui recueille les eaux de pluie.|A channel at the eaves that collects rainwater.
faitiere|Faîtière|Ridge capping|Pièce de couverture qui recouvre la jonction des deux versants au sommet du toit.|The cover piece closing the joint of the two roof slopes at the top.
bac|Bac acier|Profiled steel sheet|Tôle d'acier nervurée utilisée en couverture ou comme coffrage de plancher.|Ribbed steel sheeting used for roofing or as formwork for floors.
lanterneau|Lanterneau|Rooflight|Élément vitré en toiture qui apporte la lumière et peut servir au désenfumage.|A glazed unit on a roof that lets in light and can vent smoke.
""")
def hangar(s):
    s += R(0, 300, 720, 60, SOIL, "none", 0) + L(0, 300, 720, 300, INK, 2)
    for x in (130, 500):
        s.rect(None, x, 300, 90, 52, CONC)
    for x in (175, 545):
        s.line(None, x, 118, x, 292, ACIER, 12)
        s.line("pied", x, 262, x, 292, ACIER, 12)
    s.line(None, 171, 120, 361, 67, ACIER, 12)
    s.line(None, 359, 67, 549, 120, ACIER, 12)
    s.poly("jarret", [(181, 122), (181, 164), (238, 106)], GRIS)
    s.poly("jarret", [(539, 122), (539, 164), (482, 106)], GRIS)
    s.line("potelet", 300, 92, 300, 298, "#64748B", 8)
    s.path("bac", "M163,108 L360,53 L557,108", "#9CA3AF", 6, "none", "9 2")
    s.path("faitiere", "M336,60 L360,46 L384,60", "#7C2D12", 5)
    s.path("cheneau", "M150,104 V120 H168 V110", "#1D4ED8", 5)
    s.path("cheneau", "M570,104 V120 H552 V110", "#1D4ED8", 5)
    s.path("lanterneau", "M420,68 Q452,40 478,84 Z", INK, 1.6, GLASS)
    for x in (175, 545):
        s.path("tige", f"M{x - 12},288 V340 H{x - 21} M{x + 12},288 V340 H{x + 21}", "#111827", 3.4)
        s.rect("platine pied", x - 19, 292, 38, 9, "#334155")
        s.rect("beche_pp", x - 5, 301, 10, 22, "#334155")
    s.tag("jarret", 14, 150, "Jarret", "Haunch", (195, 138))
    s.tag("potelet", 250, 228, "Potelet", "Gable post", (300, 190), "middle")
    s.tag("pied", 14, 250, "Pied de poteau", "Column base", (172, 272))
    s.tag("platine", 706, 262, "Platine d'assise", "Base plate", (560, 296), "end")
    s.tag("tige", 706, 330, "Tige d'ancrage", "Anchor rod", (566, 340), "end")
    s.tag("beche_pp", 232, 330, "Bêche de pied de poteau", "Base shear key", (178, 314))
    s.tag("cheneau", 14, 60, "Chéneau", "Eaves gutter", (152, 114))
    s.tag("faitiere", 286, 30, "Faîtière", "Ridge capping", (358, 48), "middle")
    s.tag("lanterneau", 442, 30, "Lanterneau", "Rooflight", (450, 62), "middle")
    s.tag("bac", 706, 60, "Bac acier", "Steel sheeting", (520, 97), "end")


@scene(CM, """
palee|Palée de stabilité|Vertical bracing|Contreventement placé dans le plan d'une façade, entre deux poteaux, qui conduit les efforts horizontaux aux fondations.|Bracing in a wall plane between two columns that carries horizontal forces down to the foundations.
lisse|Lisse de bardage|Side rail|Profilé horizontal fixé aux poteaux qui supporte le bardage.|A horizontal member fixed to the columns that supports the cladding.
bardage|Bardage|Cladding|Revêtement extérieur léger qui ferme et protège les façades.|A light outer skin that closes and protects the walls.
sabliere|Poutre sablière|Eaves beam|Poutre qui relie les têtes des poteaux le long de la façade.|A beam linking the column heads along the side wall.
poutre_vent|Poutre au vent|Wind girder|Contreventement en treillis placé dans le plan de la toiture, qui reporte le vent des pignons vers les palées.|A trussed bracing in the roof plane that takes the gable wind loads to the wall bracing.
lierne|Lierne|Sag rod|Barre qui relie les pannes entre elles pour réduire leur flèche dans le plan du toit.|A rod tying purlins together to reduce their sag in the roof plane.
""")
def stabilite(s):
    xs = (200, 290, 380, 470, 560)
    s += L(180, 160, 580, 160, INK, 2.4)
    s.rect("bardage", 470, 40, 90, 120, "#D1D5DB", "none", 0)
    for x in range(482, 560, 13):
        s.line("bardage", x, 42, x, 158, "#9CA3AF", 2)
    for y in (80, 120):
        s.line("lisse", 200, y, 560, y, "#64748B", 4)
    for x in xs:
        s.line(None, x, 38, x, 160, ACIER, 7)
    s.line("sabliere", 200, 40, 560, 40, "#334155", 8)
    s.line("palee", 200, 40, 290, 160, "#B91C1C", 3.4)
    s.line("palee", 290, 40, 200, 160, "#B91C1C", 3.4)
    s.txt(380, 186, "Toiture vue de dessus", 13, MUTED, 600, "middle", None, True)
    for x in xs:
        s.line(None, x, 200, x, 320, ACIER, 6)
    for y in (200, 230, 260, 290, 320):
        s.line(None, 200, y, 560, y, GRIS, 3)
    for y in (200, 230, 260, 290):
        s.line("poutre_vent", 200, y, 290, y + 30, "#B91C1C", 2.6)
        s.line("poutre_vent", 290, y, 200, y + 30, "#B91C1C", 2.6)
    for x in (335, 425, 515):
        s.line("lierne", x, 200, x, 320, "#D97706", 2.6, "6 3")
    s.tag("sabliere", 14, 24, "Poutre sablière", "Eaves beam", (232, 40))
    s.tag("palee", 14, 84, "Palée de stabilité", "Vertical bracing", (221, 68))
    s.tag("bardage", 706, 50, "Bardage", "Cladding", (528, 58), "end")
    s.tag("lisse", 706, 134, "Lisse de bardage", "Side rail", (552, 120), "end")
    s.tag("poutre_vent", 14, 232, "Poutre au vent", "Wind girder", (220, 240))
    s.tag("lierne", 706, 262, "Lierne", "Sag rod", (515, 245), "end")


@scene(CM, """
pont|Pont roulant|Overhead crane|Appareil de levage qui se déplace sur des rails placés en hauteur dans un atelier ou un hangar.|A lifting machine travelling on high rails inside a workshop or warehouse.
chemin|Chemin de roulement|Crane runway beam|Poutre qui porte le rail sur lequel circule le pont roulant.|The beam carrying the rail on which an overhead crane runs.
console|Console de pont roulant|Crane corbel|Pièce en saillie sur un poteau qui porte le chemin de roulement.|A bracket projecting from a column that carries the crane runway beam.
chariot|Chariot de levage|Crane trolley|Partie mobile du pont roulant qui porte le crochet et se déplace le long de la poutre.|The moving part of a crane that carries the hook along the bridge beam.
echantignole|Échantignole|Purlin cleat|Petite pièce fixée sur la traverse qui maintient la panne en place.|A small bracket fixed to the rafter that holds a purlin in place.
""")
def halle(s):
    s += L(60, 300, 640, 300, INK, 2.4)
    for x in (130, 590):
        s.line(None, x, 58, x, 300, ACIER, 14)
    s.path(None, "M130,60 L360,28 L590,60", ACIER, 10)
    s.poly("console", [(137, 150), (176, 150), (137, 182)], GRIS)
    s.poly("console", [(583, 150), (544, 150), (583, 182)], GRIS)
    for x in (160, 560):
        s.poly("chemin", profil_i(x, 141, 24, 18, 4, 5), "#334155")
    s.rect("pont", 150, 108, 420, 18, "#FBBF24")
    for x in (160, 560):
        s.circ("pont", x, 129, 5, "#1F2933")
    s.rect("chariot", 395, 126, 50, 18, "#6B7280")
    s.line("chariot", 420, 144, 420, 184, INK, 2.4)
    s.path("chariot", "M420,184 v8 q0,9 -8,9 q-7,0 -7,-7", INK, 3)
    s += R(614, 96, 92, 92, PAPER, MUTED, 1.4, 46)
    s += L(556, 56, 622, 112, MUTED, 1.2, "4 3")
    s.line(None, 626, 170, 694, 150, ACIER, 10)
    s.path(None, "M650,126 H670 V152 H684", "#64748B", 5)
    s.poly("echantignole", [(644, 162), (644, 134), (658, 158)], "#B91C1C")
    s.tag("pont", 360, 72, "Pont roulant", "Overhead crane", (360, 114), "middle")
    s.tag("chemin", 186, 226, "Chemin de roulement", "Crane runway beam", (160, 148))
    s.tag("console", 540, 266, "Console de pont roulant", "Crane corbel", (574, 166), "end")
    s.tag("chariot", 392, 182, "Chariot de levage", "Crane trolley", (400, 138), "end")
    s.tag("echantignole", 706, 232, "Échantignole", "Purlin cleat", (649, 156), "end")


@scene(CM, """
ipe|Profilé IPE|IPE section|Profilé en I aux ailes étroites et parallèles, surtout utilisé pour les poutres.|An I section with narrow parallel flanges, used mainly for beams.
hea|Profilé HEA|HEA section|Profilé en H à larges ailes, assez léger, utilisé en poteau comme en poutre.|A fairly light wide flange H section used for both columns and beams.
heb|Profilé HEB|HEB section|Profilé en H à larges ailes, plus épais et plus lourd que le HEA, pour les fortes charges.|A wide flange H section, thicker and heavier than HEA, for large loads.
upn|Profilé UPN|UPN channel|Profilé en U dont les ailes ont une épaisseur variable.|A U shaped channel with tapered flanges.
corniere|Cornière|Angle section|Profilé en L très utilisé dans les treillis et les contreventements.|An L shaped section widely used in trusses and bracing.
creux|Profil creux|Hollow section|Tube carré, rectangulaire ou rond, efficace en compression et en torsion.|A square, rectangular or round tube that works well in compression and torsion.
prs|Profil reconstitué soudé|Welded plate girder|Poutre fabriquée en soudant des tôles, aux dimensions sur mesure (PRS).|A beam built up by welding plates to custom dimensions.
froid|Profil formé à froid|Cold formed section|Profilé mince obtenu par pliage d'une tôle, en C, Z ou sigma, employé pour les pannes et les lisses.|A thin section folded from sheet in a C, Z or sigma shape, used for purlins and rails.
""")
def profiles(s):
    s.separations(4, 2)
    s.poly("ipe", profil_i(90, 70, 46, 96, 9, 7), GRIS)
    s.poly("hea", profil_i(270, 70, 90, 86, 9, 7), GRIS)
    s.poly("heb", profil_i(450, 70, 90, 90, 17, 13), GRIS)
    s.poly("upn", [(608, 22), (652, 22), (652, 28), (622, 37), (622, 103), (652, 112), (652, 118), (608, 118)], GRIS)
    s.poly("corniere", [(52, 202), (66, 202), (66, 278), (128, 278), (128, 292), (52, 292)], GRIS)
    s.rect("creux", 228, 206, 84, 84, GRIS, INK, 1.8, 10)
    s.rect(None, 240, 218, 60, 60, PAPER, INK, 1.6, 6)
    s.poly("prs", profil_i(450, 248, 80, 100, 12, 8), GRIS)
    for dx in (-4, 4):
        for y, dy in ((210, 9), (286, -9)):
            s.poly("prs", [(450 + dx, y), (450 + dx * 3.2, y), (450 + dx, y + dy)], "#B91C1C")
    s.path("froid", "M654,224 V206 H606 V292 H654 V274", GRIS, 8)
    grille(s, (("ipe", "Profilé IPE", "IPE section"), ("hea", "Profilé HEA", "HEA section"),
               ("heb", "Profilé HEB", "HEB section"), ("upn", "Profilé UPN", "UPN channel"),
               ("corniere", "Cornière", "Angle section"), ("creux", "Profil creux", "Hollow section"),
               ("prs", "Profil soudé PRS", "Welded girder"), ("froid", "Profil formé à froid", "Cold formed section")))


@scene(CM, """
ame|Âme d'un profilé|Web|Partie centrale d'un profilé, qui reprend surtout l'effort tranchant.|The central plate of a section, which mainly carries shear.
aile|Aile d'un profilé|Flange|Partie large d'un profilé, appelée aussi semelle, qui reprend surtout le moment fléchissant.|The wide plate of a section, which mainly carries the bending moment.
conge|Congé de raccordement|Root fillet|Arrondi entre l'âme et l'aile d'un profilé laminé.|The rounded transition between web and flange in a rolled section.
raidisseur|Raidisseur|Stiffener|Plaque soudée sur un profilé pour empêcher l'âme de se déformer sous une charge concentrée.|A plate welded to a section to stop the web deforming under a concentrated load.
voilement|Voilement|Local buckling|Cloquage d'une paroi mince comprimée ou cisaillée, avant que toute la pièce ne cède.|Waving of a thin plate in compression or shear before the whole member fails.
""")
def parties_profil(s):
    for y in (70, 264):
        s.rect("aile", 115, y, 150, 26, "#CBD5E1")
    s.rect("ame", 182, 96, 16, 168, "#CBD5E1")
    for x, sx in ((198, 1), (182, -1)):
        for y, sy in ((96, 1), (264, -1)):
            s.path("conge", f"M{x},{y} h{16 * sx} q{-16 * sx},0 {-16 * sx},{16 * sy} Z", INK, 1.2, GRIS)
    s.rect(None, 390, 126, 300, 124, "#E5E7EB")
    for y in (110, 250):
        s.rect(None, 390, y, 300, 16, ACIER)
    s.rect("raidisseur", 534, 126, 12, 124, "#64748B")
    s.rect("raidisseur", 392, 126, 10, 124, "#64748B")
    s.arrow(None, 540, 60, 540, 108, LOAD, 4, 14)
    s += P([(400, 266), (386, 290), (414, 290)], INK) + P([(680, 266), (666, 290), (694, 290)], INK)
    for x in (578, 614, 650):
        s.path("voilement", f"M{x},132 q26,28 6,56 q-20,28 6,56", "#B91C1C", 3.2)
    s.tag("aile", 14, 30, "Aile d'un profilé", "Flange", (130, 74))
    s.tag("ame", 14, 190, "Âme d'un profilé", "Web", (186, 190))
    s.tag("conge", 14, 330, "Congé de raccordement", "Root fillet", (203, 258))
    s.tag("raidisseur", 470, 40, "Raidisseur", "Stiffener", (540, 150), "middle")
    s.tag("voilement", 640, 326, "Voilement", "Local buckling", (622, 236), "middle")


@scene(CM, """
about|Platine d'about|End plate|Plaque soudée au bout d'une poutre pour la boulonner à un poteau ou à une autre poutre.|A plate welded to a beam end so it can be bolted to a column or another beam.
boulon_hr|Boulon HR|High strength bolt|Boulon à haute résistance serré fortement, qui peut assembler par frottement entre les pièces.|A high strength bolt tightened hard, able to join parts by friction between them.
eclisse|Éclisse|Splice plate|Plaque boulonnée ou soudée qui raccorde deux profilés bout à bout.|A bolted or welded plate joining two sections end to end.
pas|Pas des boulons|Bolt pitch|Distance entre les axes de deux boulons voisins.|The distance between the centres of two neighbouring bolts.
pince|Pince|Edge distance|Distance entre l'axe d'un boulon et le bord de la pièce.|The distance from a bolt centre to the edge of the part.
boulon|Boulon|Bolt|Vis à tête associée à un écrou, pour assembler deux pièces.|A headed screw with a nut that fastens two parts together.
rondelle|Rondelle|Washer|Anneau plat placé sous l'écrou pour répartir le serrage.|A flat ring under the nut that spreads the clamping force.
ecrou|Écrou|Nut|Pièce taraudée qui se visse sur la tige d'un boulon pour serrer.|A threaded piece screwed onto a bolt to tighten it.
soudure|Soudure d'angle|Fillet weld|Cordon de section triangulaire déposé entre deux pièces perpendiculaires.|A weld of triangular section laid between two parts at right angles.
gorge|Gorge d'une soudure|Weld throat|Plus petite épaisseur d'un cordon de soudure, utilisée pour le calculer.|The smallest thickness of a weld, used to design it.
""")
def assemblages(s):
    s.rect(None, 50, 60, 50, 232, "#E5E7EB")
    for x in (50, 90):
        s.rect(None, x, 60, 10, 232, ACIER)
    s.rect(None, 112, 142, 138, 66, "#E5E7EB")
    for y in (130, 208):
        s.rect(None, 112, y, 138, 12, ACIER)
    s.rect("about", 100, 112, 12, 126, GRIS)
    for y in (122, 160, 190, 228):
        s.line("boulon_hr", 90, y, 112, y, "#111827", 4)
        s.rect("boulon_hr", 82, y - 6, 8, 12, "#111827")
        s.rect("boulon_hr", 112, y - 5, 9, 10, "#111827")
    for x in (300, 394):
        s.rect(None, x, 142, 90, 66, "#E5E7EB")
        for y in (130, 208):
            s.rect(None, x, y, 90, 12, ACIER)
    s.rect("eclisse", 350, 146, 84, 58, GRIS)
    for x in (368, 416):
        for y in (160, 190):
            s.circ(None, x, y, 6, "#111827")
    s += L(422, 160, 448, 160, MUTED, 1) + L(422, 190, 448, 190, MUTED, 1)
    s += L(350, 204, 350, 232, MUTED, 1) + L(368, 196, 368, 232, MUTED, 1)
    s.dim("pas", 448, 160, 448, 190)
    s.dim("pince", 350, 228, 368, 228)
    s.rect(None, 545, 110, 120, 20, "#CBD5E1")
    s.rect(None, 545, 130, 120, 20, "#E2E8F0")
    s.line("boulon", 605, 104, 605, 192, "#334155", 14)
    s.rect("boulon", 585, 90, 40, 20, "#334155")
    s.rect("rondelle", 579, 150, 52, 8, "#B45309")
    s.rect("ecrou", 584, 158, 42, 22, "#1F2937")
    s.rect(None, 540, 320, 150, 14, ACIER)
    s.rect(None, 607, 280, 14, 40, ACIER)
    s.poly("soudure", [(607, 320), (607, 298), (585, 320)], "#B91C1C")
    s.poly("soudure", [(621, 320), (621, 298), (643, 320)], "#B91C1C")
    s.line("gorge", 621, 320, 632, 309, INK, 2.6)
    s.tag("about", 70, 30, "Platine d'about", "End plate", (106, 114), "middle")
    s.tag("boulon_hr", 14, 330, "Boulon HR", "High strength bolt", (86, 230))
    s.tag("eclisse", 392, 60, "Éclisse", "Splice plate", (392, 148), "middle")
    s.tag("pas", 440, 262, "Pas des boulons", "Bolt pitch", (448, 178), "middle")
    s.tag("pince", 296, 262, "Pince", "Edge distance", (358, 230), "middle")
    s.tag("boulon", 506, 92, "Boulon", "Bolt", (586, 98), "middle")
    s.tag("ecrou", 506, 176, "Écrou", "Nut", (584, 170), "middle")
    s.tag("rondelle", 706, 212, "Rondelle", "Washer", (626, 156), "end")
    s.tag("soudure", 706, 250, "Soudure d'angle", "Fillet weld", (596, 314), "end")
    s.tag("gorge", 480, 330, "Gorge de soudure", "Weld throat", (630, 312), "middle")


@scene(CM, """
galva|Galvanisation|Galvanising|Revêtement de zinc appliqué par immersion qui protège l'acier de la corrosion.|A zinc coating applied by dipping that protects steel against corrosion.
intum|Peinture intumescente|Intumescent paint|Peinture qui gonfle sous la chaleur et forme une mousse qui protège l'acier du feu.|A paint that swells with heat into a foam that shields steel from fire.
nuance|Nuance d'acier|Steel grade|Désignation de la résistance d'un acier, par exemple S235, S275 ou S355.|The label for a steel's strength, for example S235, S275 or S355.
classe|Classe de section|Cross section class|Classement de 1 à 4 selon la capacité d'une section à se plastifier avant de voiler.|A ranking from 1 to 4 of a section's ability to yield before buckling locally.
laminage|Laminage à chaud|Hot rolling|Mise en forme de l'acier chauffé en le faisant passer entre des cylindres.|Shaping heated steel by passing it between rollers.
plasma|Découpe plasma|Plasma cutting|Découpe d'une tôle par un jet de gaz ionisé très chaud.|Cutting plate with a very hot jet of ionised gas.
arc|Soudage à l'arc|Arc welding|Soudage qui fait fondre le métal grâce à un arc électrique.|Welding that melts the metal with an electric arc.
couple|Serrage au couple|Torque tightening|Serrage d'un boulon avec une clé réglée sur un effort précis.|Tightening a bolt with a wrench set to a given torque.
""")
def acier_divers(s):
    s.separations(4, 2)
    s.rect("galva", 36, 66, 108, 52, "#CBD5E1")
    s.poly(None, profil_i(90, 62, 30, 56, 6, 5), ACIER)
    s.line("galva", 44, 78, 136, 78, "#64748B", 3)
    s.poly("intum", profil_i(270, 62, 80, 90, 20, 22), "#FECACA")
    s.poly(None, profil_i(270, 62, 62, 72, 9, 7), ACIER)
    for x in (222, 306):
        s.path(None, f"M{x},112 q-6,-14 6,-30 q0,12 8,14 q6,10 -2,16 Z", "#DC2626", 1.4, "#FCA5A5")
    s.rect("nuance", 390, 36, 120, 76, GRIS)
    s.txt(450, 68, "S235", 22, INK, 700, "middle", "nuance")
    s.txt(450, 98, "S355", 22, INK, 700, "middle", "nuance")
    for i, x in enumerate((570, 610, 650, 690)):
        s.poly("classe", profil_i(x, 62, 28, 56, 9 - 2 * i, 8 - 2 * i), GRIS)
        s.txt(x, 112, str(i + 1), 16, INK, 700, "middle", "classe")
    s.poly(None, [(20, 232), (60, 232), (84, 249), (160, 249), (160, 259), (84, 259), (60, 276), (20, 276)], "#DC2626")
    s.circ("laminage", 82, 222, 27, GRIS)
    s.circ("laminage", 82, 286, 27, GRIS)
    s.rect(None, 200, 272, 140, 14, ACIER)
    s.poly("plasma", [(256, 204), (284, 204), (275, 250), (265, 250)], "#334155")
    s.line("plasma", 270, 250, 270, 271, "#0EA5E9", 6)
    for dx, dy in ((-24, 16), (-18, 4), (22, 12), (26, 0)):
        s.line(None, 270, 272, 270 + dx, 272 + dy, "#D97706", 2)
    s.rect(None, 390, 272, 130, 14, ACIER)
    s.line("arc", 502, 220, 456, 266, "#334155", 6)
    s.line("arc", 502, 220, 528, 206, "#B91C1C", 13)
    for dx, dy in ((-18, -6), (-12, -18), (0, -20), (16, 2), (-20, 6)):
        s.line(None, 452, 270, 452 + dx, 270 + dy, "#D97706", 2.4)
    s.rect(None, 562, 278, 70, 14, ACIER)
    s.line("couple", 596, 262, 694, 226, "#334155", 12)
    s.circ(None, 596, 264, 12, GRIS)
    s.circ("couple", 596, 264, 17, "none", "#334155", 7)
    s.path("couple", "M660,208 q22,12 22,40", "#B91C1C", 3)
    s.poly("couple", [(675, 246), (689, 246), (682, 258)], "#B91C1C")
    grille(s, (("galva", "Galvanisation", "Galvanising"), ("intum", "Peinture intumescente", "Intumescent paint"),
               ("nuance", "Nuance d'acier", "Steel grade"), ("classe", "Classe de section", "Section class"),
               ("laminage", "Laminage à chaud", "Hot rolling"), ("plasma", "Découpe plasma", "Plasma cutting"),
               ("arc", "Soudage à l'arc", "Arc welding"), ("couple", "Serrage au couple", "Torque tightening")))
