"""Béton et béton armé."""
from dessin import *

BA = "Béton et béton armé"


@scene(BA, """
enrobage|Enrobage|Concrete cover|Épaisseur de béton entre le parement et l'armature la plus proche. Il protège l'acier de la corrosion et du feu.|Thickness of concrete between the surface and the nearest bar. It protects steel against corrosion and fire.
cadre|Cadre|Stirrup|Armature fermée qui entoure les barres longitudinales, les maintient en place et reprend une partie de l'effort tranchant.|A closed bar that surrounds the main bars, holds them in place and resists part of the shear force.
long|Armatures longitudinales|Longitudinal bars|Barres placées dans le sens de la longueur d'une pièce. Elles reprennent surtout la traction et parfois la compression.|Bars running along the length of a member. They mainly resist tension and sometimes compression.
parement|Parement|Concrete face|Surface visible d'un ouvrage en béton ou en maçonnerie, dont la qualité d'aspect est souvent exigée.|The exposed surface of a concrete or masonry structure, often subject to finish requirements.
crochet|Crochet à 135°|135° hook|Retour de l'extrémité d'un cadre plié à 135 degrés vers le noyau. Il empêche le cadre de s'ouvrir, surtout sous séisme.|The end of a stirrup bent 135 degrees into the core. It stops the stirrup from opening, especially during earthquakes.
epingle|Épingle|Cross tie|Petite barre droite à crochets qui relie deux armatures opposées pour les empêcher de flamber ou de s'écarter.|A short hooked bar linking two opposite main bars to stop them from buckling or spreading.
ligature|Fil de ligature|Tie wire|Fil d'acier recuit et souple qui attache les barres entre elles pour que la cage garde sa forme pendant le bétonnage.|Soft annealed wire that ties bars together so the cage keeps its shape while concrete is placed.
cale|Cale d'enrobage|Bar spacer|Petite pièce en plastique ou en mortier placée entre l'armature et le coffrage pour garantir l'enrobage prévu.|A small plastic or mortar piece between reinforcement and formwork that guarantees the design cover.
""")
def enrobage(s):
    s.beton(270, 36, 180, 292)
    if s.h("enrobage"):
        s += PATH("M270,36H450V328H270Z M300,66V298H420V66Z", "none", 0, "#F39A3C", extra='fill-rule="evenodd" fill-opacity="0.8"')
    if s.h("parement"):
        s += R(270, 36, 180, 292, "none", ACCENT, 7)
    s += R(300, 66, 120, 232, "none", s.c("cadre", ARMA), 9 if s.h("cadre") else 6, 12)
    s.line("crochet", 303, 74, 328, 99, ARMA, 6, cap="round")
    s.line("crochet", 309, 68, 334, 93, ARMA, 6, cap="round")
    s.line("epingle", 309, 182, 411, 182, ARMA, 5, cap="round")
    s.path("epingle", "M314,196 L309,182 M406,196 L411,182", ARMA, 5)
    for x, y, r in [(317, 280, 10), (360, 280, 10), (403, 280, 10), (404, 82, 9), (343, 82, 9), (318, 182, 9), (402, 182, 9)]:
        s.circ("long", x, y, r, ARMA)
    s.line("ligature", 306, 269, 328, 291, "#6B7280", 2.5)
    s.line("ligature", 328, 269, 306, 291, "#6B7280", 2.5)
    s.rect("cale", 270, 232, 27, 18, "#8D8A83")
    s.dim("enrobage", 271, 144, 297, 144, "c")
    s.tag("parement", 24, 36, "Parement", "Concrete face", (270, 56))
    s.tag("crochet", 24, 94, "Crochet à 135°", "135° hook", (318, 84))
    s.tag("enrobage", 24, 154, "Enrobage", "Concrete cover", (284, 164))
    s.tag("cale", 24, 232, "Cale d'enrobage", "Bar spacer", (274, 241))
    s.tag("ligature", 24, 312, "Fil de ligature", "Tie wire", (314, 284))
    s.tag("cadre", 500, 80, "Cadre", "Stirrup", (421, 120))
    s.tag("epingle", 500, 170, "Épingle", "Cross tie", (385, 182))
    s.tag("long", 500, 264, "Armatures longitudinales", "Longitudinal bars", (411, 280))


@scene(BA, """
trans|Armatures transversales|Shear reinforcement|Cadres, étriers et épingles placés perpendiculairement aux barres principales pour reprendre l'effort tranchant.|Stirrups, links and ties placed across the main bars to resist shear.
inf|Aciers inférieurs|Bottom bars|Barres placées en bas d'une poutre. En travée elles reprennent la traction due au moment positif.|Bars at the bottom of a beam. In the span they carry the tension caused by positive moment.
montage|Aciers de montage|Hanger bars|Barres fines placées en partie haute pour tenir les cadres en position, sans rôle de calcul principal.|Light top bars that hold the stirrups in position, with no main design role.
chapeau|Chapeaux|Top support bars|Aciers placés en haut au droit des appuis pour reprendre le moment négatif.|Top bars placed over supports to resist negative moment.
esp|Espacement des cadres|Stirrup spacing|Distance entre deux cadres successifs. Il est réduit près des appuis, là où l'effort tranchant est maximal.|Distance between successive stirrups. It is reduced near supports, where shear is highest.
coupe|Coupe transversale|Cross section|Dessin d'une pièce tranchée perpendiculairement à sa longueur, qui montre sa forme et la position des aciers.|A drawing of a member cut across its length, showing its shape and the position of the bars.
""")
def ferraillage(s):
    s.beton(40, 120, 440, 120)
    s.line("montage", 50, 133, 470, 133, ARMA, 3)
    s.line("chapeau", 50, 144, 150, 144, ARMA, 6)
    s.line("chapeau", 370, 144, 470, 144, ARMA, 6)
    s.line("inf", 50, 227, 470, 227, ARMA, 6)
    for x in [60, 78, 96, 114, 132, 168, 206, 246, 286, 326, 362, 388, 406, 424, 442, 460]:
        s.line("trans", x, 128, x, 232, "#6B4F3A", 2.6)
    s += pin(60, 240) + roller(460, 240)
    s += L(150, 108, 150, 256, INK, 1.4, "8 4 2 4")
    s.txt(150, 104, "A", anchor="middle")
    s.txt(150, 271, "A", anchor="middle")
    s.dim("esp", 96, 284, 114, 284, "s1", dy=-9)
    s.dim("esp", 246, 284, 286, 284, "s2", dy=-9)
    s.rect("coupe", 550, 120, 110, 150, CONC)
    s += R(566, 136, 78, 118, "none", s.c("trans", "#6B4F3A"), 5, 10)
    for x, y in [(578, 148), (632, 148)]:
        s += CIRC(x, y, 6, s.f("montage", ARMA, ACCENT))
    for x, y in [(578, 242), (605, 242), (632, 242)]:
        s += CIRC(x, y, 9, s.f("inf", ARMA, ACCENT))
    s.txt(605, 108, "Coupe A-A", anchor="middle", k="coupe")
    s.tag("montage", 16, 48, "Aciers de montage", "Hanger bars", (200, 133))
    s.tag("chapeau", 232, 48, "Chapeaux", "Top support bars", (132, 144))
    s.tag("trans", 410, 48, "Armatures transversales", "Shear reinforcement", (326, 130))
    s.tag("inf", 16, 322, "Aciers inférieurs", "Bottom bars", (176, 228))
    s.tag("esp", 266, 322, "Espacement des cadres", "Stirrup spacing", (266, 290), "middle")
    s.tag("coupe", 605, 322, "Coupe transversale", "Cross section", (605, 272), "middle")


@scene(BA, """
recouv|Recouvrement|Lap splice|Chevauchement de deux barres sur une longueur suffisante pour que l'effort passe de l'une à l'autre à travers le béton.|Overlap of two bars over a length long enough to transfer the force from one to the other through the concrete.
ancrage|Longueur d'ancrage|Anchorage length|Longueur de barre noyée dans le béton nécessaire pour transmettre tout son effort sans glisser.|Length of bar embedded in concrete needed to transfer its full force without slipping.
adherence|Adhérence|Bond|Liaison entre l'acier et le béton qui les fait travailler ensemble. Sans elle le béton armé ne fonctionne pas.|The grip between steel and concrete that makes them act together. Without it reinforced concrete cannot work.
coupleur|Coupleur|Bar coupler|Manchon mécanique, souvent fileté, qui raboute deux barres bout à bout sans recouvrement.|A mechanical sleeve, often threaded, that joins two bars end to end without lapping.
ha|Barre à haute adhérence|Ribbed bar|Barre d'armature munie de nervures qui augmentent fortement son adhérence au béton. On la note HA.|A reinforcing bar with ribs that greatly improve its bond with concrete.
""")
def recouvrement(s):
    s.beton(120, 88, 480, 204)

    def barre(k, x1, x2, y):
        nonlocal s
        s.line(k, x1, y, x2, y, ARMA, 9, cap="round")
        for x in range(int(x1) + 8, int(x2) - 4, 16):
            s += L(x, y - 7, x + 5, y + 7, s.c("ha", "#7A1812", ACCENT_DARK), 3 if s.h("ha") else 2)

    barre(None, 44, 300, 124)
    barre(None, 44, 420, 188)
    barre("ha", 260, 676, 206)
    barre(None, 44, 676, 264)
    for x in (140, 180, 220, 260):
        s.arrow("adherence", x, 111, x + 26, 111, INK, 1.8, 7)
    s.rect("recouv", 260, 172, 160, 50, "none", ACCENT_DARK, 1.6, 6, 'fill-opacity="0.45" stroke-dasharray="7 4"')
    if s.h("recouv"):
        barre(None, 262, 418, 188)
        barre(None, 262, 418, 206)
    s.dim("ancrage", 120, 146, 300, 146, "lb", dy=18)
    s.dim("recouv", 260, 236, 420, 236, "lr", dy=17)
    s.rect("coupleur", 372, 253, 56, 22, STEEL, INK, 1.8, 3)
    s += arrow(44, 124, 12, 124, LOAD, 4, 12) + arrow(44, 188, 12, 188, LOAD, 4, 12) + arrow(676, 206, 708, 206, LOAD, 4, 12)
    s.tag("ancrage", 190, 40, "Longueur d'ancrage", "Anchorage length", (170, 144), "middle")
    s.tag("adherence", 350, 40, "Adhérence", "Bond", (283, 111))
    s.tag("ha", 500, 40, "Barre à haute adhérence", "Ribbed bar", (545, 204))
    s.tag("recouv", 706, 126, "Recouvrement", "Lap splice", (416, 176), "end")
    s.tag("coupleur", 400, 322, "Coupleur", "Bar coupler", (400, 277), "middle")


@scene(BA, """
pleine|Dalle pleine|Solid slab|Plancher en béton armé d'épaisseur constante, coulé en une seule masse sans vides.|A reinforced concrete floor of uniform thickness, cast solid with no voids.
nervuree|Dalle nervurée|Ribbed slab|Dalle mince renforcée par des nervures régulières, plus légère qu'une dalle pleine pour les grandes portées.|A thin slab stiffened by regular ribs, lighter than a solid slab for long spans.
alveolee|Dalle alvéolée|Hollow core slab|Élément préfabriqué traversé par des vides longitudinaux, souvent précontraint, qui allège le plancher.|A precast element with longitudinal voids, often prestressed, that makes the floor lighter.
predalle|Prédalle|Precast plank|Fine dalle préfabriquée qui sert de coffrage perdu puis travaille avec le béton coulé par dessus.|A thin precast slab that serves as permanent formwork and then acts with the concrete poured on top.
plancher|Plancher-dalle|Flat slab|Dalle qui repose directement sur les poteaux, sans poutres, ce qui libère la hauteur sous plafond.|A slab resting directly on columns with no beams, which frees up ceiling height.
chapiteau|Chapiteau|Column capital|Évasement en tête de poteau qui élargit la surface d'appui de la dalle et réduit le risque de poinçonnement.|A flare at the top of a column that widens the slab support and reduces punching risk.
poincon|Poinçonnement|Punching shear|Rupture locale où le poteau transperce la dalle en détachant un cône de béton.|A local failure where the column punches through the slab, pushing out a cone of concrete.
""")
def dalles(s):
    s += L(240, 12, 240, 348, GRID, 2) + L(480, 12, 480, 348, GRID, 2) + L(12, 180, 708, 180, GRID, 2)
    s.beton(30, 58, 180, 40, "pleine")
    s += pin(46, 98) + roller(194, 98)
    s.beton(270, 54, 180, 18, "nervuree")
    for x in (282, 330, 378, 424):
        s.beton(x, 72, 14, 32, "nervuree")
    s.beton(510, 56, 180, 46, "alveolee")
    for x in (532, 566, 600, 634, 668):
        s += CIRC(x, 79, 13, PAPER)
    s.beton(30, 250, 180, 16, "predalle")
    s += R(30, 222, 180, 28, "#C4C0B6", INK, 1.2, 0, 'fill-opacity="0.55"')
    s += PATH("M36,256 L52,232 L68,256 L84,232 L100,256 L116,232 L132,256 L148,232 L164,256 L180,232 L196,256 M36,232H204", ARMA, 1.8)
    s.beton(270, 206, 180, 18, "plancher")
    s.beton(348, 224, 24, 68, "plancher")
    s.poly("chapiteau", [(320, 224), (400, 224), (372, 248), (348, 248)], CONC)
    s += ground(336, 384, 292)
    s.beton(510, 228, 180, 26)
    s.beton(585, 254, 30, 40)
    s.path("poincon", "M585,254 L558,228 M615,254 L642,228", ARMA, 3.5)
    s.path("poincon", "M558,228 H642 L615,254 H585 Z", "#7A1812", 1.4, "none")
    s.arrow("poincon", 600, 318, 600, 298, LOAD, 3.4, 11)
    s += udl(520, 680, 200, 224, 6)
    s.tag("pleine", 120, 142, "Dalle pleine", "Solid slab", None, "middle")
    s.tag("nervuree", 360, 142, "Dalle nervurée", "Ribbed slab", None, "middle")
    s.tag("alveolee", 600, 142, "Dalle alvéolée", "Hollow core slab", None, "middle")
    s.tag("predalle", 120, 322, "Prédalle", "Precast plank", (120, 270), "middle")
    s.tag("plancher", 290, 322, "Plancher-dalle", "Flat slab", (288, 224), "middle")
    s.tag("chapiteau", 424, 322, "Chapiteau", "Column capital", (385, 236), "middle")
    s.tag("poincon", 600, 337, "Poinçonnement", "Punching shear", None, "middle")


@scene(BA, """
plancher|Plancher à corps creux|Rib and block floor|Plancher composé de poutrelles, d'entrevous qui remplissent les vides et d'une dalle de compression. Très courant au Maroc.|A floor made of joists, hollow filler blocks and a topping slab. Very common in Morocco.
entrevous|Entrevous|Filler block|Bloc creux posé entre les poutrelles d'un plancher, aussi appelé hourdis. Il coffre et allège la dalle.|A hollow block laid between floor joists. It acts as formwork and lightens the slab.
poutrelle|Poutrelle|Joist|Petite poutre rapprochée d'un plancher qui transmet les charges de la dalle aux poutres porteuses.|A small, closely spaced floor beam that carries slab loads to the main beams.
compression|Dalle de compression|Topping slab|Dalle mince coulée sur les entrevous et les poutrelles. Elle répartit les charges et solidarise le plancher.|A thin slab cast over blocks and joists. It spreads loads and ties the floor together.
treillis|Treillis soudé|Welded wire mesh|Grille d'aciers soudés à leurs croisements, qui limite la fissuration des dalles et dallages.|A grid of bars welded at the crossings, used to control cracking in slabs.
""")
def corps_creux(s):
    s.beton(70, 96, 580, 34, "compression plancher")
    s.line("treillis", 78, 112, 642, 112, ARMA, 2)
    for x in range(90, 640, 28):
        s.circ("treillis", x, 112, 3, ARMA, ARMA)
    centres = [100, 273, 447, 620]
    for c1, c2 in zip(centres, centres[1:]):
        x, w = c1 + 13, c2 - c1 - 26
        s.rect("entrevous plancher", x, 130, w, 90, "#E9D8C4")
        cw = (w - 40) / 3
        for i in range(3):
            s += R(round(x + 10 + i * (cw + 10), 1), 143, round(cw, 1), 63, PAPER, "#8A6A4A", 1.4, 6)
    for c in centres:
        s.beton(c - 13, 130, 26, 90, "poutrelle plancher")
        s.beton(c - 32, 220, 64, 26, "poutrelle plancher")
        for dx in (-18, 0, 18):
            s += CIRC(c + dx, 234, 4.5, ARMA)
    s += R(68, 246, 584, 9, "#E6E2D8")
    s.dim(None, 668, 97, 668, 130, "4 cm", dx=8, dy=5, anchor="start")
    s.dim(None, 668, 130, 668, 246, "16 cm", dx=6, dy=5, anchor="start")
    s.tag("compression", 40, 36, "Dalle de compression", "Topping slab", (150, 100))
    s.tag("treillis", 330, 36, "Treillis soudé", "Welded wire mesh", (342, 111))
    s.tag("entrevous", 96, 310, "Entrevous", "Filler block", (186, 200))
    s.tag("poutrelle", 447, 310, "Poutrelle", "Joist", (447, 246), "middle")
    s.tag("plancher", 610, 310, "Plancher à corps creux", "Rib and block floor", None, "middle")


@scene(BA, """
voile|Voile en béton armé|Shear wall|Mur porteur en béton armé qui reprend les charges verticales et les efforts horizontaux du vent et du séisme.|A reinforced concrete wall that carries vertical loads and horizontal wind and earthquake forces.
poteau|Poteau|Column|Élément vertical qui transmet les charges des poutres et des dalles vers les fondations, surtout en compression.|A vertical member carrying beam and slab loads down to the foundations, mainly in compression.
dalle|Dalle|Slab|Élément plan horizontal qui reçoit les charges d'un plancher et les transmet aux poutres, voiles ou poteaux.|A flat horizontal element that receives floor loads and passes them to beams, walls or columns.
retombee|Retombée de poutre|Beam downstand|Partie de la poutre qui dépasse sous la dalle. Elle augmente la hauteur utile et la rigidité.|The part of a beam projecting below the slab. It increases effective depth and stiffness.
gousset|Gousset en béton|Haunch|Épaississement triangulaire à la jonction d'une poutre et de son appui, qui renforce la zone la plus sollicitée.|A triangular thickening at a beam support that strengthens the most stressed zone.
corbeau|Corbeau|Corbel|Console très courte en saillie d'un poteau ou d'un mur, qui sert d'appui à une poutre.|A very short cantilever projecting from a column or wall to support a beam.
noyee|Poutre noyée|Concealed beam|Poutre dont toute la hauteur est comprise dans l'épaisseur de la dalle, donc invisible sous le plafond.|A beam kept within the slab thickness, so it cannot be seen from below.
allege|Poutre en allège|Upstand beam|Poutre qui dépasse au dessus de la dalle au lieu de descendre en dessous.|A beam that projects above the slab instead of below it.
""")
def elements_ba(s):
    s += ground(30, 690, 316)
    s.beton(60, 92, 30, 224, "voile")
    s.beton(330, 108, 30, 208, "poteau")
    s.beton(600, 108, 30, 208, "poteau")
    s.beton(60, 74, 570, 18, "dalle")
    s.beton(90, 92, 540, 30, "retombee")
    s.poly("gousset", [(330, 122), (292, 122), (330, 156)], CONC)
    s.poly("gousset", [(360, 122), (398, 122), (360, 156)], CONC)
    s.poly("corbeau", [(600, 188), (562, 188), (562, 204), (600, 228)], CONC)
    s.beton(470, 164, 118, 24)
    s.beton(590, 40, 40, 34, "allege")
    s.beton(120, 208, 170, 30)
    s += R(176, 208, 58, 30, "none", INK, 1.4, 0, 'stroke-dasharray="5 3"')
    s.rect("noyee", 176, 208, 58, 30, "url(#beton)", INK, 1.2)
    for x in (184, 198, 212, 226):
        s += CIRC(x, 214, 3, ARMA, ARMA) + CIRC(x, 232, 3.6, ARMA, ARMA)
    s.txt(205, 200, "Coupe d'une dalle", 13, MUTED, 500, "middle", italic=True)
    s.tag("dalle", 150, 32, "Dalle", "Slab", (170, 76))
    s.tag("retombee", 250, 32, "Retombée de poutre", "Beam downstand", (262, 110))
    s.tag("allege", 440, 32, "Poutre en allège", "Upstand beam", (592, 54))
    s.tag("voile", 104, 152, "Voile", "Shear wall", (86, 160))
    s.tag("gousset", 222, 162, "Gousset", "Haunch", (312, 132))
    s.tag("poteau", 374, 260, "Poteau", "Column", (358, 250))
    s.tag("corbeau", 450, 214, "Corbeau", "Corbel", (566, 200))
    s.tag("noyee", 205, 276, "Poutre noyée", "Concealed beam", (205, 240), "middle")


@scene(BA, """
marche|Marche|Step|Surface horizontale sur laquelle on pose le pied, et par extension chaque degré d'un escalier.|The horizontal surface you step on, and by extension each step of a stair.
contre|Contremarche|Riser|Face verticale située entre deux marches successives.|The vertical face between two successive steps.
giron|Giron|Going|Profondeur utile d'une marche, mesurée à l'horizontale entre deux nez de marche successifs.|Usable depth of a step, measured horizontally between successive nosings.
hauteur|Hauteur de marche|Rise|Différence de niveau entre deux marches. Un bon escalier respecte la relation de Blondel, 2h + g entre 60 et 64 cm.|Level difference between two steps. A comfortable stair follows Blondel's rule, 2h + g between 60 and 64 cm.
nez|Nez de marche|Nosing|Arête avant d'une marche, souvent renforcée ou antidérapante.|The front edge of a step, often reinforced or made non-slip.
paillasse|Paillasse|Stair waist slab|Dalle inclinée en béton armé qui porte les marches d'un escalier.|The sloping reinforced concrete slab that carries the steps.
palier|Palier|Landing|Plateforme horizontale au départ, à l'arrivée ou entre deux volées d'escalier.|A level platform at the start, end or between two flights of stairs.
volee|Volée|Flight|Suite continue de marches entre deux paliers.|A continuous run of steps between two landings.
limon|Limon|Stringer|Poutre inclinée sur le côté d'un escalier, dans laquelle les marches sont encastrées ou sur laquelle elles reposent.|A sloping side beam that holds or supports the ends of the steps.
emmarche|Emmarchement|Stair width|Largeur utile d'un escalier, mesurée perpendiculairement au sens de la montée.|The clear width of a stair, measured across the direction of travel.
echappee|Échappée|Headroom|Hauteur libre verticale entre une marche et le plafond ou la volée située au dessus.|Clear vertical height between a step and the ceiling or flight above.
garde|Garde-corps|Guardrail|Barrière de protection contre les chutes placée au bord d'un vide, avec une main courante.|A protective barrier with a handrail that prevents falls at an open edge.
""")
def escalier(s):
    pts_dessus = [(150, 300)]
    for i in range(7):
        x, y = 150 + 40 * i, 300 - 26 * (i + 1)
        pts_dessus += [(x, y), (x + 40, y)]
    corps = pts_dessus + [(560, 118), (560, 142), (450, 142), (170, 318), (150, 318)]
    s.poly("paillasse volee", corps, CONC)
    for i in range(7):
        x, y = 150 + 40 * i, 300 - 26 * (i + 1)
        s.line("marche", x, y, x + 40, y, INK, 3)
        s.line("contre", x, y + 26, x, y, INK, 3)
    s.rect("palier", 430, 118, 130, 24, CONC)
    s += R(120, 40, 120, 14, CONC)
    s.dim("echappee", 205, 55, 205, 247)
    s.path("garde", "M150,212 L390,56 H560", "#374151", 5)
    for i in (0, 2, 4, 6):
        x, y = 150 + 40 * i, 300 - 26 * (i + 1)
        s.line("garde", x + 4, y, x + 4, y - 62 + 3, "#374151", 3)
    s.line("garde", 545, 118, 545, 56, "#374151", 3)
    s.circ("nez", 270, 196, 6, "#FFFFFF")
    s.dim("giron", 310, 158, 350, 158, "g", dy=-8)
    s.dim("hauteur", 366, 170, 366, 144, "h", dx=12, dy=5)
    s.dim("volee", 186, 342, 466, 166)
    s += R(600, 190, 80, 110, "#FFFFFF")
    for y in range(206, 300, 16):
        s += L(600, y, 680, y, MUTED, 1.2)
    s.line("limon", 600, 190, 600, 300, INK, 5)
    s.line("limon", 680, 190, 680, 300, INK, 5)
    s.dim("emmarche", 600, 312, 680, 312)
    s.txt(640, 182, "Vue en plan", 13, MUTED, 500, "middle", italic=True)
    s.tag("echappee", 24, 44, "Échappée", "Headroom", (205, 100))
    s.tag("nez", 24, 132, "Nez de marche", "Nosing", (268, 196))
    s.tag("marche", 24, 188, "Marche", "Step", (250, 222))
    s.tag("contre", 24, 248, "Contremarche", "Riser", (190, 261))
    s.tag("paillasse", 40, 320, "Paillasse", "Stair waist slab", (214, 274))
    s.tag("giron", 262, 96, "Giron", "Going", (325, 157))
    s.tag("palier", 590, 94, "Palier", "Landing", (520, 130))
    s.tag("garde", 430, 26, "Garde-corps", "Guardrail", (470, 55))
    s.tag("hauteur", 410, 204, "Hauteur de marche", "Rise", (367, 164))
    s.tag("volee", 400, 290, "Volée", "Flight", (330, 251))
    s.tag("limon", 640, 144, "Limon", "Stringer", (680, 196), "middle")
    s.tag("emmarche", 640, 338, "Emmarchement", "Stair width", None, "middle")


@scene(BA, """
precont|Béton précontraint|Prestressed concrete|Béton comprimé à l'avance par des aciers tendus, pour annuler ou réduire les tractions dues aux charges de service.|Concrete compressed in advance by tensioned steel to cancel or reduce tension caused by service loads.
cable|Câble de précontrainte|Prestressing tendon|Ensemble de torons en acier à très haute résistance, tendus pour comprimer le béton.|A group of very high strength steel strands tensioned to compress the concrete.
ancrage|Ancrage de précontrainte|Anchorage device|Pièce métallique qui bloque le câble tendu et transmet son effort au béton à l'extrémité de la pièce.|A steel device that locks the tensioned tendon and transfers its force to the end of the member.
gaine|Gaine de précontrainte|Tendon duct|Conduit noyé dans le béton dans lequel passe le câble en post-tension.|A duct cast into the concrete through which a post-tensioned tendon runs.
coulis|Coulis d'injection|Grout|Mélange fluide de ciment et d'eau injecté dans la gaine pour protéger le câble de la corrosion.|A fluid cement and water mix injected into the duct to protect the tendon from corrosion.
verin|Vérin de mise en tension|Stressing jack|Appareil hydraulique qui tire le câble avec un effort contrôlé avant son blocage.|A hydraulic device that pulls the tendon to a controlled force before it is locked off.
post|Post-tension|Post-tensioning|Précontrainte où les câbles sont tendus après le durcissement du béton, en prenant appui sur la pièce.|Prestressing in which tendons are stressed after the concrete has hardened, reacting against the member.
pre|Prétension|Pretensioning|Précontrainte où les fils sont tendus avant le coulage du béton, sur un banc de préfabrication.|Prestressing in which wires are tensioned before casting, on a precasting bed.
""")
def precontrainte(s):
    s.beton(110, 74, 390, 100, "precont")
    s += pin(136, 174) + roller(474, 174)
    s.path("gaine", "M110,104 Q305,196 500,104", "#8B95A3", 13)
    s.path("cable post", "M82,91 Q305,209 500,104", ARMA, 4)
    s.path("cable post", "M110,104 Q305,196 500,104", ARMA, 4)
    s.rect("ancrage post", 96, 84, 14, 42, ASPHALT)
    s.rect("ancrage post", 500, 84, 14, 42, ASPHALT)
    s.rect("verin post", 34, 84, 48, 32, "#F2C14E", INK, 1.8, 6)
    s += arrow(30, 100, 4, 100, LOAD, 5, 14)
    s += CIRC(620, 112, 50, CONC)
    s.circ("gaine", 620, 112, 33, "#C9CED6")
    s.circ("coulis", 620, 112, 27, "#B7C4B0")
    for dx, dy in [(0, 0), (-12, -7), (12, -7), (-12, 9), (12, 9), (0, -15), (0, 16)]:
        s.circ("cable", 620 + dx, 112 + dy, 5, ARMA, "#5A2E1A")
    s.txt(620, 52, "Coupe de la gaine", 13, MUTED, 500, "middle", italic=True)
    s.rect("pre", 40, 258, 16, 70, CONC)
    s.rect("pre", 456, 258, 16, 70, CONC)
    s.rect("pre", 110, 278, 292, 34, "url(#beton)", INK, 1.2)
    for y in (286, 303):
        s.line("pre", 30, y, 482, y, ARMA, 2)
    s += ground(30, 484, 328)
    s.txt(256, 268, "Banc de préfabrication", 13, MUTED, 500, "middle", italic=True)
    s.tag("verin", 16, 40, "Vérin", "Stressing jack", (56, 84))
    s.tag("ancrage", 150, 40, "Ancrage", "Anchorage", (104, 84))
    s.tag("precont", 250, 40, "Béton précontraint", "Prestressed concrete", (290, 76))
    s.tag("gaine", 530, 222, "Gaine", "Tendon duct", (608, 142))
    s.tag("coulis", 640, 222, "Coulis", "Grout", (636, 132))
    s.tag("cable", 216, 222, "Câble", "Tendon", (290, 150))
    s.tag("post", 370, 222, "Post-tension", "Post-tensioning", (440, 128))
    s.tag("pre", 520, 300, "Prétension", "Pretensioning", (482, 294))


@scene(BA, """
neutre|Axe neutre|Neutral axis|Ligne d'une section fléchie où la contrainte est nulle. Elle sépare la zone comprimée de la zone tendue.|The line in a bent section where stress is zero. It separates compression from tension.
utile|Hauteur utile|Effective depth|Distance entre la fibre la plus comprimée et le centre des armatures tendues, notée d.|Distance from the most compressed fibre to the centre of the tension bars, written d.
levier|Bras de levier|Lever arm|Distance z entre la résultante de compression du béton et la résultante de traction de l'acier.|Distance z between the concrete compression resultant and the steel tension resultant.
deform|Diagramme des déformations|Strain diagram|Représentation de l'allongement et du raccourcissement de chaque fibre, linéaire sur la hauteur de la section.|A plot of the stretching and shortening of each fibre, linear over the section depth.
rect|Diagramme rectangulaire simplifié|Rectangular stress block|Hypothèse de calcul qui remplace la contrainte réelle du béton comprimé par un rectangle équivalent.|A design assumption replacing the real concrete stress curve with an equivalent rectangle.
aciers|Section d'acier tendu|Tension steel area|Aire totale des armatures tendues d'une section, notée As. C'est le résultat principal d'un calcul en flexion.|Total area of tension reinforcement in a section, written As. It is the key output of a bending design.
""")
def section_ba(s):
    s.beton(130, 64, 110, 240)
    s.rect(None, 130, 64, 110, 72, "#B9B4A8", INK, 1)
    for x in (152, 185, 218):
        s.circ("aciers", x, 280, 10, ARMA)
    s.dim("utile", 100, 64, 100, 280, "d", dx=-12, dy=5)
    s.line("neutre", 118, 158, 660, 158, INK, 1.8, "8 5")
    s += L(350, 56, 350, 312, INK, 1.6)
    s.poly("deform", [(350, 64), (392, 64), (350, 158)], "#D6E4F2", LOAD, 1.6)
    s.poly("deform", [(350, 158), (298, 280), (350, 280)], "#F4D4D1", ARMA, 1.6)
    s.txt(398, 70, "εb", k="deform")
    s.txt(290, 296, "εs", k="deform")
    s += L(500, 56, 500, 312, INK, 1.6)
    s.rect("rect", 500, 64, 70, 76, "#D6E4F2", LOAD, 1.8)
    for y in (78, 102, 126):
        s.arrow("rect", 568, y, 504, y, LOAD, 2, 8)
    s += arrow(628, 102, 578, 102, LOAD, 4, 12) + arrow(502, 280, 572, 280, REBAR, 4, 12)
    s.txt(636, 107, "Fc")
    s.txt(580, 285, "Fs")
    s.dim("levier", 660, 102, 660, 280, "z", dx=14, dy=5)
    s.tag("utile", 16, 30, "Hauteur utile d", "Effective depth", (100, 84))
    s.tag("deform", 350, 30, "Déformations", "Strain diagram", (372, 70), "middle")
    s.tag("rect", 535, 30, "Bloc rectangulaire", "Stress block", (546, 66), "middle")
    s.tag("neutre", 248, 188, "Axe neutre", "Neutral axis", (270, 159))
    s.tag("levier", 626, 214, "Bras de levier", "Lever arm", (660, 190), "end")
    s.tag("aciers", 185, 326, "Acier tendu As", "Tension steel", (185, 291), "middle")


@scene(BA, """
flex|Fissure de flexion|Flexural crack|Fissure presque verticale qui naît sur la face tendue, là où le moment fléchissant est maximal.|A nearly vertical crack starting on the tension face where bending moment is greatest.
tranch|Fissure d'effort tranchant|Shear crack|Fissure inclinée à environ 45 degrés près des appuis, que les cadres servent à coudre.|A crack inclined at about 45 degrees near supports, which stirrups are there to stitch.
tendue|Fibre tendue|Tension fibre|Fibre d'une section fléchie qui s'allonge. Pour une poutre sur deux appuis, c'est la fibre du bas.|The fibre of a bent section that stretches. In a simply supported beam it is at the bottom.
comprimee|Fibre comprimée|Compression fibre|Fibre d'une section fléchie qui se raccourcit. Pour une poutre sur deux appuis, c'est la fibre du haut.|The fibre of a bent section that shortens. In a simply supported beam it is at the top.
bielle|Bielle de compression|Compression strut|Bande de béton inclinée, entre deux fissures, qui conduit l'effort vers l'appui en compression.|An inclined band of concrete between cracks that carries force to the support in compression.
""")
def fissures(s):
    s += udl(110, 610, 70, 116, 11)
    s.beton(80, 122, 560, 100)
    s.poly("bielle", [(150, 222), (192, 222), (266, 122), (224, 122)], "#C9C3B6", MUTED, 1.2, 'fill-opacity="0.8"')
    s += pin(100, 222) + roller(620, 222)
    for x, h in [(318, 52), (346, 70), (376, 62), (406, 48)]:
        s.path("flex", f"M{x},222 l4,-{h // 3} l-5,-{h // 3} l4,-{h // 3}", ARMA, 3)
    for x in (136, 196):
        s.path("tranch", f"M{x},222 l16,-20 l6,-22 l20,-24", ARMA, 3)
    for x in (584, 524):
        s.path("tranch", f"M{x},222 l-16,-20 l-6,-22 l-20,-24", ARMA, 3)
    s.line("comprimee", 80, 123, 640, 123, "#6B7280", 3)
    s.line("tendue", 80, 221, 640, 221, "#6B7280", 3)
    s.tag("comprimee", 360, 34, "Fibre comprimée", "Compression fibre", (470, 122), "middle")
    s.tag("bielle", 16, 34, "Bielle de compression", "Compression strut", (220, 152))
    s.tag("tranch", 16, 312, "Fissure d'effort tranchant", "Shear crack", (164, 190))
    s.tag("flex", 362, 290, "Fissure de flexion", "Flexural crack", (350, 190), "middle")
    s.tag("tendue", 610, 312, "Fibre tendue", "Tension fibre", (470, 222), "middle")


@scene(BA, """
toupie|Camion toupie|Transit mixer|Camion à cuve tournante qui transporte le béton frais sans qu'il se sépare ni ne prenne.|A truck with a rotating drum that carries fresh concrete without letting it segregate or set.
bpe|Béton prêt à l'emploi|Ready-mixed concrete|Béton fabriqué en centrale selon une formule contrôlée puis livré frais sur le chantier.|Concrete batched at a plant to a controlled mix and delivered fresh to site.
aiguille|Aiguille vibrante|Poker vibrator|Vibrateur que l'on plonge dans le béton frais pour chasser l'air et remplir le coffrage.|A vibrator dipped into fresh concrete to drive out air and fill the formwork.
segreg|Ségrégation|Segregation|Séparation des constituants du béton frais, les gros granulats descendant au fond.|Separation of fresh concrete ingredients, with coarse aggregate sinking to the bottom.
ressuage|Ressuage|Bleeding|Remontée d'une partie de l'eau à la surface du béton frais après sa mise en place.|Rising of some mix water to the surface of fresh concrete after placing.
cure|Cure du béton|Concrete curing|Protection du béton jeune contre la dessiccation, par arrosage, bâche ou produit de cure, pour qu'il durcisse bien.|Protecting young concrete from drying by watering, covering or a curing compound so it hardens properly.
decoffr|Décoffrage|Formwork striking|Retrait du coffrage une fois que le béton a atteint une résistance suffisante.|Removal of formwork once the concrete has reached enough strength.
""")
def beton_frais(s):
    s += ground(12, 708, 204)
    s.rect("toupie", 22, 152, 196, 20, ASPHALT)
    s.rect("toupie", 22, 110, 48, 62, "#F2C14E", INK, 1.8, 6)
    s.rect(None, 30, 118, 28, 22, GLASS)
    s.poly("toupie bpe", [(84, 150), (104, 92), (188, 68), (212, 94), (196, 150)], "#C9CED6")
    s += PATH("M112,150 L134,84 M148,150 L174,72", MUTED, 2)
    for x in (48, 126, 188):
        s += CIRC(x, 186, 18, "#22272E") + CIRC(x, 186, 6, "#D1D5DB")
    s.path("bpe", "M210,118 C240,140 262,120 282,78", "#8D8A83", 9)
    s.beton(266, 80, 64, 124, "bpe")
    s.line(None, 262, 70, 262, 204, "#8A6A4A", 6)
    s.line(None, 334, 70, 334, 204, "#8A6A4A", 6)
    s.line("aiguille", 368, 34, 300, 140, ASPHALT, 3.5)
    s.rect("aiguille", 291, 118, 14, 40, STEEL, INK, 1.6, 7)
    s.rect(None, 420, 64, 60, 140, "#E6E2D8")
    for i, (x, y, r) in enumerate([(436, 188, 11), (462, 190, 10), (448, 170, 10), (466, 162, 8), (434, 160, 8), (452, 142, 6)]):
        s.circ("segreg", x, y, r, "#8D8A83")
    s.circ("segreg", 446, 96, 2.5, "#8D8A83")
    s.circ("segreg", 462, 118, 3, "#8D8A83")
    s.beton(520, 168, 180, 36)
    s.rect("ressuage", 520, 160, 180, 8, WATER, LOAD, 1)
    for x, y in [(540, 150), (580, 140), (636, 152), (672, 138)]:
        s.circ("ressuage", x, y, 3.5, WATER, LOAD)
    s.beton(30, 304, 170, 34)
    s.path("cure", "M30,304 q21,-14 42,0 t43,0 t42,0 t43,0", "#6FA8DC", 3)
    for x in (58, 100, 142, 184):
        s.arrow("cure", x - 12, 266, x, 290, LOAD, 2, 8)
    s.beton(306, 254, 40, 84)
    s.line("decoffr", 302, 254, 302, 338, "#8A6A4A", 8)
    s.line("decoffr", 372, 262, 390, 336, "#8A6A4A", 8)
    s.arrow("decoffr", 352, 288, 376, 280, INK, 2.4, 9)
    s += ground(282, 412, 338)
    s.tag("toupie", 24, 34, "Camion toupie", "Transit mixer", (110, 104))
    s.tag("bpe", 170, 34, "Béton prêt à l'emploi", "Ready-mixed concrete", (262, 112))
    s.tag("aiguille", 372, 34, "Aiguille vibrante", "Poker vibrator", None)
    s.tag("segreg", 450, 236, "Ségrégation", "Segregation", (450, 206), "middle")
    s.tag("ressuage", 610, 112, "Ressuage", "Bleeding", (606, 162), "middle")
    s.tag("cure", 114, 236, "Cure du béton", "Concrete curing", None, "middle")
    s.tag("decoffr", 430, 306, "Décoffrage", "Formwork striking", (390, 310))


@scene(BA, """
ciment|Ciment|Cement|Liant hydraulique en poudre fine qui durcit au contact de l'eau et colle les granulats entre eux.|A fine powder binder that hardens with water and glues the aggregates together.
sable|Sable|Sand|Granulat fin, de taille inférieure à 4 mm environ, qui remplit les vides entre les graviers.|Fine aggregate, roughly under 4 mm, that fills the gaps between coarser stones.
gravier|Gravier|Gravel|Granulat grossier qui forme le squelette du béton et lui apporte sa rigidité.|Coarse aggregate that forms the skeleton of concrete and gives it stiffness.
granulats|Granulats|Aggregates|Ensemble des sables et graviers utilisés dans les bétons, mortiers et chaussées.|The sands and gravels used in concrete, mortar and pavements.
eau|Eau de gâchage|Mixing water|Eau ajoutée au mélange pour hydrater le ciment et rendre le béton maniable.|Water added to the mix to hydrate the cement and make the concrete workable.
adjuvant|Adjuvant|Admixture|Produit ajouté en petite quantité pour modifier le béton, par exemple plastifiant, retardateur ou accélérateur.|A product added in small amounts to change concrete behaviour, such as a plasticiser, retarder or accelerator.
ec|Rapport eau sur ciment|Water cement ratio|Masse d'eau divisée par la masse de ciment. Plus il est faible, plus le béton est résistant et durable.|Mass of water divided by mass of cement. The lower it is, the stronger and more durable the concrete.
mortier|Mortier|Mortar|Mélange de liant, de sable et d'eau, sans gravier, pour les joints, les enduits et les scellements.|A mix of binder, sand and water, without gravel, used for joints, renders and bedding.
betonniere|Bétonnière|Concrete mixer|Machine à cuve tournante qui malaxe les constituants pour obtenir un béton homogène.|A machine with a rotating drum that blends the ingredients into uniform concrete.
""")
def composition(s):
    s.poly("ciment", [(46, 62), (106, 62), (112, 140), (40, 140)], "#C8BFA8")
    s.txt(76, 106, "CEM", 16, anchor="middle")
    for x, y, r in [(170, 132, 4), (180, 138, 4), (190, 130, 4), (200, 137, 4), (210, 131, 4), (184, 122, 4), (196, 120, 4), (190, 110, 4), (172, 140, 3), (214, 140, 3)]:
        s.circ("sable granulats", x, y, r, "#E3C578", "#A8873C", 1)
    for x, y, r in [(280, 126, 14), (308, 128, 12), (294, 106, 13), (264, 134, 9), (326, 135, 8)]:
        s.circ("gravier granulats", x, y, r, "#A9A59B")
    s.path("eau", "M394,66 C404,90 420,104 420,120 A26,26 0 1 1 368,120 C368,104 384,90 394,66 Z", LOAD, 1.8, WATER)
    s.rect("adjuvant", 470, 90, 40, 50, "#9CC59A", INK, 1.6, 6)
    s.rect("adjuvant", 481, 70, 18, 20, "#9CC59A", INK, 1.6, 2)
    s.path("ec", "M36,48 V40 H112 V48 M394,48 V40 M76,40 H394", INK, 1.8)
    s += L(160, 154, 336, 154, s.c("granulats", MUTED), 3 if s.h("granulats") else 1.4)
    for x in (76, 190, 294, 394, 490):
        s += arrow(x, 204 if x != 190 else 204, 300 if x < 300 else 340, 236, MUTED, 1.4, 7)
    s.poly("betonniere", [(270, 250), (370, 250), (386, 286), (350, 320), (290, 320), (254, 286)], "#F2C14E")
    s += L(290, 320, 270, 344, INK, 4) + L(350, 320, 370, 344, INK, 4) + ground(240, 400, 344)
    s.path("mortier", "M556,276 H680 L660,322 H576 Z", INK, 1.8, "#BDB8AE")
    s.path("mortier", "M600,276 L636,246 L648,256 L622,276", INK, 1.6, "#C9CED6")
    s.txt(618, 344, "ciment + sable + eau", 13, MUTED, 500, "middle", italic=True)
    s.tag("ciment", 76, 174, "Ciment", "Cement", None, "middle")
    s.tag("sable", 190, 174, "Sable", "Sand", None, "middle")
    s.tag("gravier", 288, 174, "Gravier", "Gravel", None, "middle")
    s.tag("eau", 402, 174, "Eau de gâchage", "Mixing water", None, "middle")
    s.tag("adjuvant", 530, 174, "Adjuvant", "Admixture", (505, 138), "middle")
    s.tag("ec", 240, 20, "Rapport eau sur ciment", "Water cement ratio", None, "middle")
    s.tag("granulats", 90, 252, "Granulats", "Aggregates", (170, 156), "middle")
    s.tag("betonniere", 440, 288, "Bétonnière", "Concrete mixer", (382, 284))
    s.tag("mortier", 618, 208, "Mortier", "Mortar", (618, 258), "middle")


@scene(BA, """
eprouv|Éprouvette|Test specimen|Échantillon de béton moulé, souvent cylindrique de 16 sur 32 cm, destiné aux essais de résistance.|A moulded concrete sample, often a 16 by 32 cm cylinder, used for strength testing.
compr|Résistance à la compression|Compressive strength|Contrainte maximale qu'un béton supporte avant écrasement, mesurée en général à 28 jours. On la note fc28.|The highest stress concrete can bear before crushing, usually measured at 28 days.
fendage|Essai de fendage|Splitting tensile test|Essai où un cylindre couché est comprimé selon une génératrice pour mesurer la résistance en traction.|A test where a cylinder lying on its side is loaded along a line to measure tensile strength.
flexion|Essai de flexion quatre points|Four point bending test|Essai sur une poutre chargée en deux points, qui crée une zone centrale à moment constant.|A test on a beam loaded at two points, creating a central zone of constant moment.
sclero|Scléromètre|Rebound hammer|Marteau à ressort qui estime la résistance de surface du béton à partir de son rebond, sans le détruire.|A spring hammer estimating surface strength from its rebound, without damaging the concrete.
ultra|Auscultation par ultrasons|Ultrasonic testing|Mesure de la vitesse d'une onde dans le béton pour juger son homogénéité et détecter des défauts.|Measuring wave speed through concrete to judge uniformity and detect defects.
carott|Carottage du béton|Concrete coring|Prélèvement d'un cylindre de béton dans un ouvrage existant avec une couronne diamantée.|Cutting a concrete cylinder out of an existing structure with a diamond core bit.
""")
def essais_beton(s):
    s += L(180, 12, 180, 168, GRID, 2) + L(360, 12, 360, 348, GRID, 2) + L(540, 12, 540, 168, GRID, 2) + L(12, 180, 708, 180, GRID, 2)
    s.beton(66, 34, 48, 90, "eprouv")
    s += PATH("M66,34 q24,-10 48,0 q-24,10 -48,0", INK, 1.6, "#CFCBC2")
    s.beton(246, 48, 48, 68)
    s.rect("compr", 228, 36, 84, 12, ASPHALT)
    s.rect("compr", 228, 116, 84, 12, ASPHALT)
    s.arrow("compr", 270, 12, 270, 34, LOAD, 4, 12)
    s.arrow("compr", 270, 150, 270, 130, LOAD, 4, 12)
    s += CIRC(450, 86, 40, CONC)
    s.rect("fendage", 428, 36, 44, 10, ASPHALT)
    s.rect("fendage", 428, 126, 44, 10, ASPHALT)
    s.line("fendage", 450, 48, 450, 124, ARMA, 3, "6 4")
    s.arrow("fendage", 450, 12, 450, 34, LOAD, 4, 12)
    s.beton(558, 72, 144, 34, "flexion")
    s += pin(568, 106) + roller(692, 106)
    s.arrow("flexion", 608, 30, 608, 70, LOAD, 3, 10)
    s.arrow("flexion", 652, 30, 652, 70, LOAD, 3, 10)
    s.beton(44, 204, 34, 92)
    s.rect("sclero", 92, 236, 74, 24, "#F2C14E", INK, 1.8, 8)
    s.rect("sclero", 78, 243, 16, 10, ASPHALT)
    s.beton(234, 208, 72, 84)
    s.rect("ultra", 214, 236, 20, 30, "#9CC59A", INK, 1.6, 4)
    s.rect("ultra", 306, 236, 20, 30, "#9CC59A", INK, 1.6, 4)
    s.path("ultra", "M238,251 q8,-16 16,0 t16,0 t16,0 t16,0", LOAD, 2)
    s.beton(378, 268, 160, 30)
    s.rect("carott", 434, 204, 46, 30, "#F2C14E", INK, 1.8, 4)
    s.rect("carott", 444, 234, 26, 56, STEEL)
    s.line("carott", 457, 204, 457, 192, ASPHALT, 6)
    s.beton(566, 214, 30, 72, "carott")
    s.txt(581, 302, "carotte", 13, MUTED, 500, "middle", italic=True)
    s.tag("eprouv", 90, 146, "Éprouvette", "Test specimen", None, "middle")
    s.tag("compr", 270, 168, "Compression", "Compressive strength", None, "middle")
    s.tag("fendage", 450, 156, "Essai de fendage", "Splitting test", None, "middle")
    s.tag("flexion", 630, 156, "Flexion 4 points", "4 point bending", None, "middle")
    s.tag("sclero", 90, 326, "Scléromètre", "Rebound hammer", None, "middle")
    s.tag("ultra", 270, 326, "Ultrasons", "Ultrasonic test", None, "middle")
    s.tag("carott", 500, 326, "Carottage", "Core drilling", None, "middle")


@scene(BA, """
essai|Essai d'affaissement|Slump test|Essai de chantier qui mesure la consistance du béton frais à partir de la hauteur dont il s'affaisse après démoulage.|A site test measuring the consistency of fresh concrete by how far it slumps once the mould is lifted.
cone|Cône d'Abrams|Slump cone|Moule tronconique de 30 cm de haut utilisé pour l'essai d'affaissement.|A 30 cm high truncated cone mould used for the slump test.
ouvra|Ouvrabilité|Workability|Facilité avec laquelle un béton frais se met en place et se compacte. Plus l'affaissement est grand, plus il est fluide.|How easily fresh concrete can be placed and compacted. The greater the slump, the more fluid it is.
""")
def affaissement(s):
    s += L(350, 20, 350, 340, "#C9C3B4", 1.5, "6 6")
    s += R(40, 300, 270, 12, "#8A929E")
    s.poly("cone essai", [(110, 300), (210, 300), (185, 150), (135, 150)], "#C5CCD6", INK, 2)
    s += L(127, 200, 193, 200, INK, 1.4, "5 4") + L(119, 250, 201, 250, INK, 1.4, "5 4")
    s += L(152, 96, 172, 196, "#374151", 6, cap="round")
    s.dim(None, 80, 150, 80, 300, "30 cm", dx=-8, dy=5, anchor="end")
    s.txt(196, 145, "Ø 10 cm", 14)
    s.txt(160, 334, "Ø 20 cm", 14, anchor="middle")
    s += R(370, 300, 320, 12, "#8A929E")
    s.poly("essai", [(384, 300), (484, 300), (459, 150), (409, 150)], "#C5CCD6")
    s.path("ouvra essai", "M512,300 C522,262 536,216 576,212 C616,214 636,262 662,300 Z", INK, 1.8, "url(#beton)")
    s += L(398, 146, 650, 146, "#374151", 6, cap="round") + L(576, 212, 640, 212, MUTED, 1.2, "4 3")
    s.dim("ouvra essai", 624, 150, 624, 212, "A", dx=16, dy=5)
    s.tag("essai", 196, 34, "Essai d'affaissement", "Slump test", None, "middle")
    s.tag("cone", 236, 204, "Cône d'Abrams", "Slump cone", (196, 222))
    s.tag("ouvra", 530, 84, "Ouvrabilité", "Workability", (576, 214), "middle")


@scene(BA, """
coffrage|Coffrage|Formwork|Moule provisoire ou perdu qui donne sa forme au béton frais jusqu'à son durcissement.|A temporary or permanent mould that shapes fresh concrete until it hardens.
banche|Banche|Wall form panel|Grand panneau de coffrage métallique et réutilisable pour couler les voiles.|A large reusable steel form panel used to cast walls.
etai|Étai|Prop|Support vertical ou incliné, réglable, qui soutient provisoirement un coffrage ou un ouvrage.|An adjustable vertical or inclined support that temporarily holds formwork or a structure.
etaiement|Étaiement|Shoring|Ensemble des étais et poutrelles qui portent un coffrage de plancher jusqu'à ce que le béton soit autoporteur.|The set of props and beams carrying floor formwork until the concrete can support itself.
peau|Peau coffrante|Form face|Surface du coffrage en contact avec le béton, en bois, contreplaqué ou métal. Elle détermine l'aspect du parement.|The formwork surface touching the concrete. It determines the finish of the face.
raidisseur|Raidisseur de coffrage|Waler|Pièce qui rigidifie la peau coffrante pour qu'elle ne se déforme pas sous la poussée du béton.|A member stiffening the form face so it does not bulge under concrete pressure.
tige|Tige de serrage|Form tie|Tige qui traverse le coffrage et maintient l'écartement des deux faces malgré la poussée du béton frais.|A rod through the formwork that holds the two faces at the right distance against concrete pressure.
huile|Huile de décoffrage|Release agent|Produit appliqué sur la peau coffrante pour éviter que le béton n'y colle.|A product applied to the form face so the concrete does not stick to it.
reprise|Reprise de bétonnage|Construction joint|Surface de contact entre un béton déjà durci et un béton coulé ensuite. Elle doit être nettoyée et rugueuse.|The interface between hardened concrete and newly poured concrete. It must be clean and rough.
""")
def coffrage(s):
    s += ground(20, 700, 320)
    s.beton(160, 70, 60, 250)
    s.line("reprise", 160, 214, 220, 214, "#374151", 2.5, "7 4")
    s.line("huile", 162, 70, 162, 320, "#D4A017", 3)
    s.line("huile", 218, 70, 218, 320, "#D4A017", 3)
    s.rect("peau coffrage banche", 146, 60, 14, 260, "#C79A5B")
    s.rect("peau coffrage banche", 220, 60, 14, 260, "#C79A5B")
    for y in (90, 160, 250):
        s.rect("raidisseur coffrage banche", 130, y, 16, 26, STEEL)
        s.rect("raidisseur coffrage banche", 234, y, 16, 26, STEEL)
    for y in (103, 263):
        s.line("tige", 118, y, 262, y, ASPHALT, 5)
        s.circ("tige", 118, y, 6, ASPHALT)
        s.circ("tige", 262, y, 6, ASPHALT)
    s.line("etai", 130, 160, 50, 318, "#E0A030", 8)
    s.line("etai", 250, 160, 318, 318, "#E0A030", 8)
    s.beton(400, 76, 290, 40)
    s.rect("coffrage", 400, 116, 290, 12, "#C79A5B")
    for x in range(416, 690, 62):
        s.rect("etaiement", x, 128, 18, 26, "#B08050")
    for x in (425, 487, 549, 611, 673):
        s.line("etaiement etai", x, 154, x, 320, "#E0A030", 8)
        s.line("etaiement etai", x - 12, 318, x + 12, 318, ASPHALT, 5)
    s.tag("banche", 16, 34, "Banche", "Wall form panel", (150, 72))
    s.tag("huile", 162, 34, "Huile de décoffrage", "Release agent", (218, 130))
    s.tag("coffrage", 545, 34, "Coffrage", "Formwork", (560, 122), "middle")
    s.tag("tige", 16, 112, "Tige", "Form tie", (118, 104))
    s.tag("peau", 270, 100, "Peau coffrante", "Form face", (232, 130))
    s.tag("raidisseur", 270, 160, "Raidisseur", "Waler", (249, 172))
    s.tag("reprise", 270, 222, "Reprise de bétonnage", "Construction joint", (212, 214))
    s.tag("etai", 16, 238, "Étai", "Prop", (78, 263))
    s.tag("etaiement", 545, 338, "Étaiement", "Shoring", None, "middle")
