"""Résistance des matériaux et structures."""
from dessin import *

RDM = "Résistance des matériaux"


@scene(RDM, """
perm|Charge permanente|Dead load|Charge qui agit pendant toute la vie de l'ouvrage, comme le poids propre, les revêtements et les cloisons fixes. Notée G.|A load acting for the whole life of the structure, such as self weight, finishes and fixed partitions.
expl|Charge d'exploitation|Live load|Charge variable liée à l'usage du bâtiment, comme les personnes, le mobilier ou le stockage. Notée Q.|A variable load due to the use of the building, such as people, furniture or storage.
neige|Charge de neige|Snow load|Action due au poids de la neige sur les toitures, qui dépend de la région, de l'altitude et de la pente.|The load from snow on roofs, depending on region, altitude and roof slope.
vent|Charge de vent|Wind load|Pression et succion exercées par le vent sur les façades et la toiture.|Pressure and suction exerted by wind on walls and roofs.
ponct|Charge ponctuelle|Point load|Charge concentrée sur une très petite surface, par exemple le pied d'une machine ou un poteau posé sur une poutre.|A load concentrated on a very small area, such as a machine foot or a column sitting on a beam.
descente|Descente de charges|Load takedown|Calcul qui suit les charges niveau par niveau, de la toiture jusqu'aux fondations.|The calculation that follows loads floor by floor from the roof down to the foundations.
surf|Surface d'influence|Tributary area|Partie du plancher dont les charges sont reprises par un poteau ou une poutre donnés.|The part of a floor whose loads are carried by a given column or beam.
""")
def charges(s):
    s += ground(150, 480, 300)
    for x in (200, 320, 440):
        s.line(None, x, 110, x, 300, "#8B95A3", 10)
    for y in (110, 195):
        s.rect("perm", 190, y - 6, 260, 14, CONC)
    s.rect("neige", 192, 90, 256, 12, "#FFFFFF", "#7C93A8", 1.6, 6)
    for x in range(210, 440, 34):
        s.circ("neige", x, 89, 7, "#FFFFFF", "#7C93A8")
    for y in (135, 170, 215, 250):
        s.arrow("vent", 132, y, 194, y, LOAD, 2.4, 10)
    for x in (232, 262, 292):
        s.circ("expl", x, 162, 7, "#6B7280")
        s.line("expl", x, 169, x, 180, "#374151", 4)
        s.path("expl", f"M{x - 6},189 L{x},180 L{x + 6},189", "#374151", 3)
    s.rect("expl", 352, 268, 46, 26, "#B08050")
    s.rect("expl", 404, 252, 24, 42, "#B08050")
    s.rect("ponct", 360, 82, 42, 22, ASPHALT, INK, 1.6, 3)
    s.arrow("ponct", 381, 40, 381, 80, LOAD, 5, 15)
    for y in (122, 208):
        s.arrow("descente", 320, y, 320, y + 66, REBAR, 4, 13)
    s += R(560, 130, 124, 124, "#FFFFFF")
    s.rect("surf", 591, 161, 62, 62, "#D6E4F2", LOAD, 1.6)
    for x in (560, 622, 684):
        for y in (130, 192, 254):
            s += R(x - 6, y - 6, 12, 12, INK)
    s.txt(622, 114, "Vue en plan", 13, MUTED, 500, "middle", italic=True)
    s.tag("neige", 16, 36, "Charge de neige", "Snow load", (210, 88))
    s.tag("vent", 16, 96, "Charge de vent", "Wind load", (156, 135))
    s.tag("expl", 16, 326, "Charge d'exploitation", "Live load", (256, 188))
    s.tag("ponct", 250, 30, "Charge ponctuelle", "Point load", (381, 62), "middle")
    s.tag("perm", 480, 60, "Charge permanente", "Dead load", (444, 108))
    s.tag("descente", 330, 334, "Descente de charges", "Load takedown", (320, 270))
    s.tag("surf", 622, 304, "Surface d'influence", "Tributary area", (622, 214), "middle")


@scene(RDM, """
simple|Appui simple|Roller support|Appui qui empêche le déplacement dans une seule direction. Il donne une seule réaction.|A support that prevents movement in one direction only. It provides a single reaction.
artic|Articulation|Pinned support|Liaison qui bloque les déplacements mais laisse la rotation libre. Elle donne deux réactions dans le plan.|A connection that stops translation but allows rotation. It provides two reactions in plane.
encas|Encastrement|Fixed support|Liaison qui bloque les déplacements et la rotation. Elle donne deux forces et un moment.|A connection that blocks movement and rotation. It provides two forces and a moment.
react|Réaction d'appui|Support reaction|Force ou moment que l'appui exerce sur la structure pour l'équilibrer.|The force or moment a support applies to the structure to keep it in equilibrium.
iso|Système isostatique|Statically determinate system|Structure dont les réactions se calculent avec les seules équations de la statique.|A structure whose reactions can be found with the equations of statics alone.
hyper|Système hyperstatique|Statically indeterminate system|Structure qui a plus de liaisons que nécessaire. Il faut étudier ses déformations pour la calculer.|A structure with more restraints than needed. Its deformations must be considered to solve it.
""")
def appuis(s):
    s += L(240, 14, 240, 182, "#C9C3B4", 1.5, "6 6") + L(480, 14, 480, 182, "#C9C3B4", 1.5, "6 6")
    s += L(12, 192, 708, 192, "#C9C3B4", 1.5, "6 6")
    s.beton(52, 82, 136, 20)
    if s.h("simple"):
        s += P([(80, 102), (66, 119), (94, 119)], HL, ACCENT_DARK, 3)
    s += roller(80, 102)
    s.arrow("simple react", 80, 176, 80, 134)
    s.beton(292, 82, 136, 20)
    if s.h("artic"):
        s += CIRC(322, 102, 12, HL, ACCENT_DARK, 3)
    s += pin(322, 102)
    s.arrow("artic react", 322, 176, 322, 130)
    s.arrow("artic react", 252, 102, 306, 102)
    s.rect("encas", 522, 58, 26, 92, ROCK, INK, 2)
    s.beton(548, 82, 140, 22)
    s.arrow("encas react", 562, 166, 562, 108)
    s.arrow("encas react", 492, 93, 546, 93)
    s.path("encas react", "M572,62 A40,40 0 0 1 574,134", LOAD, 3)
    s += head(572, 135, math.pi - 0.05, s.c("encas react", LOAD), 12)
    s.rect("iso", 60, 236, 230, 14, CONC)
    s += pin(72, 250) + roller(278, 250)
    s += udl(72, 278, 206, 234, 8, s.c("iso", LOAD))
    s.rect("hyper", 440, 206, 18, 76, ROCK, INK, 2)
    s.rect("hyper", 458, 236, 230, 14, CONC)
    s += roller(674, 250) + roller(560, 250)
    s += udl(468, 676, 206, 234, 8, s.c("hyper", LOAD))
    s.tag("simple", 120, 30, "Appui simple", "Roller", None, "middle")
    s.tag("artic", 360, 30, "Articulation", "Pin", None, "middle")
    s.tag("encas", 600, 30, "Encastrement", "Fixed support", None, "middle")
    s.tag("react", 210, 144, "Réactions", "Reactions", (84, 156), "middle")
    s.tag("iso", 175, 320, "Isostatique", "Determinate", (175, 251), "middle")
    s.tag("hyper", 565, 320, "Hyperstatique", "Indeterminate", (618, 251), "middle")


@scene(RDM, """
traction|Traction|Tension|Sollicitation qui tend à allonger une pièce en tirant sur ses extrémités.|A loading that tends to stretch a member by pulling its ends.
compression|Compression|Compression|Sollicitation qui tend à raccourcir une pièce en la poussant à ses extrémités.|A loading that tends to shorten a member by pushing its ends.
flexion|Flexion|Bending|Sollicitation qui courbe une pièce. Une face s'allonge et l'autre se raccourcit.|A loading that curves a member. One face stretches and the other shortens.
cisail|Cisaillement|Shear|Sollicitation qui tend à faire glisser deux parties voisines d'une pièce l'une par rapport à l'autre.|A loading that tends to slide two neighbouring parts of a member past each other.
torsion|Torsion|Torsion|Sollicitation qui fait tourner les sections d'une pièce autour de son axe.|A loading that twists the sections of a member about its axis.
normal|Effort normal|Axial force|Effort intérieur perpendiculaire à la section, noté N, qui correspond à une traction ou à une compression.|The internal force perpendicular to a section, written N, either tension or compression.
composee|Flexion composée|Combined bending and axial force|Sollicitation qui associe un moment fléchissant et un effort normal, comme dans un poteau excentré.|Loading that combines a bending moment with an axial force, as in an eccentrically loaded column.
""")
def sollicitations(s):
    s += L(240, 12, 240, 348, GRID, 2) + L(480, 12, 480, 348, GRID, 2) + L(12, 180, 708, 180, GRID, 2)
    s.rect("traction normal", 70, 70, 100, 28, CONC)
    s.arrow("traction normal", 70, 84, 24, 84, LOAD, 5, 15)
    s.arrow("traction normal", 170, 84, 216, 84, LOAD, 5, 15)
    s.rect("compression normal", 310, 70, 100, 28, CONC)
    s.arrow("compression normal", 264, 84, 308, 84, REBAR, 5, 15)
    s.arrow("compression normal", 456, 84, 412, 84, REBAR, 5, 15)
    s.path("flexion", "M520,66 Q600,110 680,66 L680,90 Q600,134 520,90 Z", INK, 1.8, "url(#beton)")
    s.arrow("flexion", 600, 30, 600, 82, LOAD, 3.4, 12)
    s += pin(528, 92) + roller(672, 92)
    s.rect("cisail", 50, 232, 72, 44, CONC)
    s.rect("cisail", 122, 250, 72, 44, CONC)
    s.arrow("cisail", 110, 204, 110, 246, LOAD, 3.4, 12)
    s.arrow("cisail", 134, 320, 134, 278, LOAD, 3.4, 12)
    s.rect("torsion", 304, 234, 112, 48, "#C9CED6", INK, 1.8, 10)
    s.path("torsion", "M310,282 Q360,258 366,234 M346,282 Q396,258 402,234", INK, 1.6)
    s.path("torsion", "M296,230 A18,30 0 0 0 296,288", LOAD, 3)
    s += head(298, 288, 0.2, s.c("torsion", LOAD), 11)
    s.path("torsion", "M424,288 A18,30 0 0 0 424,230", LOAD, 3)
    s += head(422, 230, math.pi + 0.2, s.c("torsion", LOAD), 11)
    s.rect("composee", 586, 220, 30, 82, CONC)
    s += ground(560, 642, 302)
    s.arrow("composee", 601, 192, 601, 218, LOAD, 4, 12)
    s.path("composee", "M634,224 A30,30 0 0 1 634,284", LOAD, 3)
    s += head(632, 285, math.pi - 0.1, s.c("composee", LOAD), 11)
    s.txt(580, 214, "N", anchor="end", k="composee")
    s.txt(670, 260, "M", k="composee")
    s.tag("traction", 120, 134, "Traction", "Tension", None, "middle")
    s.tag("compression", 360, 134, "Compression", "Compression", None, "middle")
    s.tag("flexion", 600, 146, "Flexion", "Bending", None, "middle")
    s.tag("cisail", 120, 336, "Cisaillement", "Shear", None, "middle")
    s.tag("torsion", 360, 326, "Torsion", "Torsion", None, "middle")
    s.tag("composee", 600, 332, "Flexion composée", "Bending and axial", None, "middle")
    s.tag("normal", 240, 30, "Effort normal N", "Axial force", None, "middle")


@scene(RDM, """
poutre|Poutre|Beam|Élément allongé, le plus souvent horizontal, qui reprend des charges en travaillant surtout en flexion.|A long, usually horizontal member that carries loads mainly in bending.
portee|Portée|Span|Distance entre les deux appuis d'une poutre ou d'une dalle.|The distance between the two supports of a beam or slab.
repartie|Charge uniformément répartie|Uniformly distributed load|Charge de même intensité sur toute une longueur, exprimée par exemple en kN par mètre.|A load of constant intensity along a length, expressed for example in kN per metre.
moment|Moment fléchissant|Bending moment|Effort intérieur qui courbe la poutre. Sous charge répartie, il vaut au maximum qL²/8 au milieu.|The internal effect that bends a beam. Under a uniform load it peaks at qL²/8 at midspan.
tranchant|Effort tranchant|Shear force|Effort intérieur parallèle à la section, maximal près des appuis, qui tend à la cisailler.|The internal force parallel to the section, largest near supports, that tends to shear it.
""")
def poutre_efforts(s):
    s += udl(210, 590, 24, 56, 11, s.c("repartie", LOAD))
    s.rect("poutre", 200, 60, 400, 18, CONC)
    s += pin(214, 78) + roller(586, 78)
    s.dim("portee", 214, 128, 586, 128, "L")
    s.poly("moment", [(214, 148)] + [(214 + 372 * i / 12, round(148 + 66 * 4 * (i / 12) * (1 - i / 12), 1)) for i in range(1, 13)], "#FBE3C8", ACCENT_DARK, 2)
    s.txt(400, 208, "qL² / 8", 15, anchor="middle", k="moment")
    s.poly("tranchant", [(214, 270), (214, 232), (400, 270)], "#D6E4F2", LOAD, 2)
    s.poly("tranchant", [(400, 270), (586, 308), (586, 270)], "#D6E4F2", LOAD, 2)
    s += L(214, 270, 586, 270, INK, 1.6)
    s.txt(206, 238, "+qL/2", 15, anchor="end", k="tranchant")
    s.txt(594, 312, "−qL/2", 15, k="tranchant")
    s.tag("repartie", 24, 30, "Charge répartie q", "Uniform load", (212, 30))
    s.tag("poutre", 24, 86, "Poutre", "Beam", (202, 70))
    s.tag("portee", 620, 118, "Portée L", "Span", (588, 128))
    s.tag("moment", 24, 178, "Moment fléchissant M", "Bending moment", (262, 176))
    s.tag("tranchant", 24, 312, "Effort tranchant V", "Shear force", (240, 250))


@scene(RDM, """
contrainte|Contrainte|Stress|Effort intérieur rapporté à la surface sur laquelle il agit, exprimé en MPa.|Internal force divided by the area it acts on, expressed in MPa.
deform|Déformation|Strain|Variation relative de longueur d'une pièce sollicitée, sans unité ou en pour mille.|Relative change in length of a loaded member, dimensionless or in per mille.
young|Module de Young|Young's modulus|Pente de la partie droite de la courbe, notée E. Plus il est grand, plus le matériau est raide.|Slope of the straight part of the curve, written E. The higher it is, the stiffer the material.
limite|Limite d'élasticité|Yield strength|Contrainte au delà de laquelle le matériau garde une déformation permanente après décharge.|The stress beyond which the material keeps a permanent strain after unloading.
elast|Domaine élastique|Elastic range|Zone où la déformation disparaît entièrement quand on retire la charge.|The range where deformation disappears completely when the load is removed.
plast|Domaine plastique|Plastic range|Zone où la déformation devient irréversible.|The range where deformation becomes irreversible.
palier|Palier plastique|Yield plateau|Partie de la courbe d'un acier doux où l'allongement augmente sans hausse de contrainte.|The part of a mild steel curve where strain grows with no increase in stress.
ecrou|Écrouissage|Strain hardening|Durcissement du métal qui, après le palier, exige de nouveau plus de contrainte pour se déformer.|Hardening of the metal which, after the plateau, needs more stress to keep deforming.
ultime|Résistance à la traction|Ultimate tensile strength|Contrainte maximale atteinte sur la courbe avant que la pièce ne commence à se rétrécir.|The highest stress on the curve, reached before the specimen starts to neck.
striction|Striction|Necking|Rétrécissement localisé de la section d'une éprouvette tendue, juste avant la rupture.|Local narrowing of a stretched specimen just before it breaks.
rupture|Rupture|Fracture|Séparation du matériau en deux parties, à la fin de la courbe.|Separation of the material into two parts, at the end of the curve.
ductile|Ductilité|Ductility|Capacité d'un matériau à se déformer beaucoup avant de rompre. C'est une qualité essentielle en zone sismique.|The ability of a material to deform a lot before breaking. It is essential in seismic zones.
""")
def courbe_acier(s):
    s.poly("elast", [(120, 296), (176, 128), (176, 296)], "#E1ECD9", "none", 0)
    s.poly("plast", [(176, 296), (176, 128), (250, 128), (300, 110), (360, 82), (430, 70), (486, 82), (540, 122), (540, 296)], "#F6E7D3", "none", 0)
    s += arrow(120, 296, 120, 24, s.c("contrainte", INK), 2.2, 11) + arrow(120, 296, 676, 296, s.c("deform", INK), 2.2, 11)
    s.line("young", 120, 296, 176, 128, LOAD, 3.4)
    s.line("palier", 176, 128, 252, 128, LOAD, 3.4)
    s.path("ecrou", "M252,128 C300,118 350,70 430,70", LOAD, 3.4)
    s.path("striction", "M430,70 C480,72 515,96 540,122", LOAD, 3.4)
    s.circ("limite", 176, 128, 6, "#FFFFFF")
    s.circ("ultime", 430, 70, 6, "#FFFFFF")
    s.line("rupture", 533, 115, 547, 129, REBAR, 4)
    s.line("rupture", 547, 115, 533, 129, REBAR, 4)
    s.path("striction", "M600,44 H690 M600,70 H690", INK, 0)
    s.path("striction", "M592,206 H624 C636,206 640,216 650,216 C660,216 664,206 676,206 H704 V238 H676 C664,238 660,228 650,228 C640,228 636,238 624,238 H592 Z", INK, 1.8, "#C9CED6")
    s.dim("ductile", 176, 316, 540, 316)
    s.tag("contrainte", 16, 36, "Contrainte σ", "Stress", (118, 70))
    s.tag("deform", 706, 330, "Déformation ε", "Strain", (650, 298), "end")
    s.tag("limite", 8, 98, "Limite d'élasticité", "Yield", (172, 127))
    s.tag("young", 16, 172, "Module E", "Young's modulus", (141, 233))
    s.tag("elast", 8, 326, "Domaine élastique", "Elastic range", (158, 268))
    s.tag("plast", 360, 210, "Domaine plastique", "Plastic range", None, "middle")
    s.tag("palier", 172, 46, "Palier plastique", "Yield plateau", (226, 128))
    s.tag("ecrou", 280, 156, "Écrouissage", "Strain hardening", (322, 102))
    s.tag("ultime", 430, 30, "Résistance ultime", "Tensile strength", (430, 66), "middle")
    s.tag("striction", 620, 172, "Striction", "Necking", (650, 214), "middle")
    s.tag("rupture", 560, 84, "Rupture", "Fracture", (543, 118))
    s.tag("ductile", 358, 342 - 6, "Ductilité", "Ductility", None, "middle")


@scene(RDM, """
centre|Centre de gravité|Centroid|Point où l'on peut considérer qu'est concentré le poids ou l'aire d'une section.|The point where the weight or area of a section can be considered concentrated.
inertie|Moment d'inertie|Second moment of area|Grandeur qui mesure la façon dont l'aire d'une section est répartie autour d'un axe. Elle gouverne la rigidité en flexion.|A measure of how section area is spread about an axis. It governs bending stiffness.
module|Module de résistance|Section modulus|Rapport entre le moment d'inertie et la distance à la fibre extrême. Il sert à calculer la contrainte maximale.|Second moment of area divided by the distance to the extreme fibre. It gives the maximum stress.
giration|Rayon de giration|Radius of gyration|Racine carrée du rapport entre inertie et aire. Il intervient dans le calcul du flambement.|Square root of inertia over area. It is used in buckling checks.
fort|Axe fort|Strong axis|Axe d'une section autour duquel l'inertie est la plus grande.|The axis of a section about which the second moment of area is greatest.
faible|Axe faible|Weak axis|Axe d'une section autour duquel l'inertie est la plus petite. Le flambement se produit d'abord autour de lui.|The axis with the smallest second moment of area. Buckling occurs about it first.
statique|Moment statique|First moment of area|Produit d'une aire par la distance de son centre à un axe. Il sert à trouver le centre de gravité et le cisaillement.|Area multiplied by the distance of its centroid to an axis. Used to locate centroids and compute shear stress.
""")
def section_i(s):
    contour = [(270, 56), (450, 56), (450, 80), (370, 80), (370, 280), (450, 280), (450, 304), (270, 304), (270, 280), (350, 280), (350, 80), (270, 80)]
    s.poly("inertie", contour, "#C9CED6")
    s.poly("statique", [(270, 56), (450, 56), (450, 80), (370, 80), (370, 180), (350, 180), (350, 80), (270, 80)], "none" if not s.h("statique") else HL, "none" if not s.h("statique") else ACCENT_DARK, 2)
    s.line("fort", 196, 180, 520, 180, INK, 1.8, "10 4 2 4")
    s.line("faible", 360, 26, 360, 340, INK, 1.8, "10 4 2 4")
    s.circ("centre", 360, 180, 7, INK)
    s.txt(520, 174, "x", k="fort")
    s.txt(368, 340, "y", k="faible")
    s.line("giration", 236, 84, 484, 84, GREEN, 1.6, "4 4")
    s.line("giration", 236, 276, 484, 276, GREEN, 1.6, "4 4")
    s.dim("giration", 244, 84, 244, 180, "i", dx=-10, dy=5)
    s.dim("module", 478, 56, 478, 180, "v", dx=12, dy=5)
    if s.h("inertie"):
        s.txt(360, 130, "I = ∫ y² dA", 16, INK, 700, "middle")
    s.tag("inertie", 16, 310, "Moment d'inertie I", "Second moment of area", (282, 298))
    s.tag("statique", 16, 50, "Moment statique S", "First moment", (300, 68))
    s.tag("giration", 16, 134, "Rayon de giration i", "Radius of gyration", (240, 132))
    s.tag("module", 706, 96, "Module W = I / v", "Section modulus", (480, 108), "end")
    s.tag("fort", 706, 214, "Axe fort", "Strong axis", (506, 181), "end")
    s.tag("faible", 420, 26, "Axe faible", "Weak axis", (361, 40))
    s.tag("centre", 566, 270, "Centre de gravité", "Centroid", (364, 184))


@scene(RDM, """
flamb|Flambement|Buckling|Instabilité d'une pièce élancée et comprimée qui se courbe brusquement sur le côté.|Sudden sideways bowing of a slender member under compression.
euler|Charge critique d'Euler|Euler critical load|Effort de compression à partir duquel une barre idéale flambe. Il vaut π²EI divisé par Lf².|The compressive force at which an ideal bar buckles. It equals π²EI divided by Lf².
lf|Longueur de flambement|Effective length|Longueur d'une barre bi-articulée qui flamberait comme la barre réelle. Elle dépend des liaisons aux extrémités.|The length of a pin ended bar that would buckle like the real one. It depends on the end restraints.
elanc|Élancement|Slenderness ratio|Rapport entre la longueur de flambement et le rayon de giration. Plus il est grand, plus le risque de flambement est élevé.|Effective length divided by radius of gyration. The higher it is, the greater the buckling risk.
deversement|Déversement|Lateral torsional buckling|Instabilité d'une poutre fléchie dont la partie comprimée s'échappe latéralement en tournant.|Instability of a beam in bending whose compressed part moves sideways and twists.
""")
def flambement(s):
    s += L(110, 80, 110, 280, "#8B95A3", 13)
    s += pin(110, 282) + CIRC(110, 80, 5, PAPER)
    s.arrow(None, 110, 34, 110, 74, LOAD, 3.4, 12)
    s += L(300, 80, 300, 282, MUTED, 1.6, "7 5")
    s.path("flamb", "M300,80 Q420,181 300,282", "#6B7A8F", 13)
    s += pin(300, 282) + CIRC(300, 80, 5, PAPER)
    s.arrow("euler", 300, 14, 300, 74, LOAD, 6, 17)
    s.txt(316, 44, "Pcr", 18, LOAD, 700, k="euler")
    s.dim("lf", 384, 80, 384, 282, "Lf", dx=14, dy=5)
    s.rect("elanc", 436, 110, 12, 172, STEEL)
    s.rect("elanc", 478, 206, 52, 76, STEEL)
    s += ground(420, 548, 282)
    s.txt(442, 100, "λ grand", 14, anchor="middle", k="elanc")
    s.txt(504, 196, "λ petit", 14, anchor="middle", k="elanc")
    ipn = "M-30,-46 H30 V-36 H6 V36 H30 V46 H-30 V36 H-6 V-36 H-30 Z"
    s += f'<g transform="translate(638,170)">{PATH(ipn, MUTED, 1.6, "none", "5 4")}</g>'
    s += f'<g transform="translate(666,182) rotate(22)">{PATH(ipn, ACCENT_DARK if s.h("deversement") else INK, 2.4, HL if s.h("deversement") else STEEL)}</g>'
    s.arrow("deversement", 614, 104, 668, 112, REBAR, 3, 11)
    s.tag("flamb", 200, 330, "Flambement", "Buckling", (341, 232), "middle")
    s.tag("euler", 130, 40, "Charge d'Euler", "Critical load", (296, 40))
    s.tag("lf", 394, 46, "Longueur de flambement", "Effective length", (384, 120))
    s.tag("elanc", 476, 322, "Élancement λ", "Slenderness", (504, 250), "middle")
    s.tag("deversement", 704, 260, "Déversement", "Lateral buckling", (666, 214), "end")


@scene(RDM, """
fleche|Flèche|Deflection|Déplacement vertical maximal d'une poutre ou d'une dalle sous l'effet des charges.|The largest vertical displacement of a beam or slab under load.
contre|Contre-flèche|Camber|Courbure vers le haut donnée à la fabrication pour compenser la flèche future.|An upward curve built in to offset the future deflection.
rigid|Rigidité en flexion|Flexural rigidity|Produit EI du module d'élasticité par le moment d'inertie. Plus il est élevé, moins la pièce fléchit.|The product EI of elastic modulus and second moment of area. The higher it is, the less the member deflects.
els|État limite de service|Serviceability limit state|Vérification du bon usage de l'ouvrage, comme la flèche, la fissuration ou les vibrations. Abrégé ELS.|A check of normal use of the structure, such as deflection, cracking or vibration.
elu|État limite ultime|Ultimate limit state|Vérification de la sécurité contre la ruine, avec des charges majorées. Abrégé ELU.|A safety check against collapse, using factored loads.
""")
def fleche_etats(s):
    s += udl(110, 450, 40, 76, 10)
    s += R(100, 84, 360, 22, "none", MUTED, 1.6, 0, 'stroke-dasharray="7 5"')
    s += pin(112, 106) + roller(448, 106)
    s += PATH("M112,95 Q280,233 448,95", INK, 24)
    s += PATH("M112,95 Q280,233 448,95", HL if s.h("fleche els rigid") else "#C9C3B6", 20)
    s.dim("fleche", 280, 95, 280, 164, "f", dx=14, dy=12)
    s.rect("rigid", 500, 60, 180, 42, "#FFFFFF", INK, 1.4, 8)
    s.txt(590, 87, "E × I", 20, INK, 700, "middle", k="rigid")
    s.rect("els", 500, 118, 180, 42, "#FFFFFF", INK, 1.4, 8)
    s.txt(590, 145, "f ≤ L / 500", 18, INK, 700, "middle", k="els")
    s += PATH("M70,292 Q180,240 290,292", INK, 16) + PATH("M70,292 Q180,240 290,292", HL if s.h("contre") else "#C9C3B6", 12)
    s += L(70, 292, 290, 292, MUTED, 1.4, "6 4") + pin(72, 298) + roller(288, 298)
    s.arrow("elu", 548, 214, 548, 262, LOAD, 7, 18)
    s.path("elu", "M440,262 L540,306 M556,306 L656,262", "#8B867A", 15)
    s += pin(442, 270) + roller(654, 270)
    s.path("elu", "M540,296 l8,8 l-6,6 l8,8", REBAR, 3)
    s.tag("fleche", 320, 190, "Flèche f", "Deflection", (284, 150))
    s.tag("contre", 180, 228, "Contre-flèche", "Camber", (180, 262), "middle")
    s.tag("rigid", 590, 34, "Rigidité EI", "Flexural rigidity", None, "middle")
    s.tag("els", 590, 186, "ELS : service", "Serviceability", None, "middle")
    s.tag("elu", 460, 220, "ELU : ruine", "Ultimate state", None, "middle")


@scene(RDM, """
treillis|Treillis|Truss|Structure faite de barres assemblées en triangles, qui travaillent surtout en traction ou en compression.|A structure of bars joined in triangles, working mainly in tension or compression.
msup|Membrure supérieure|Top chord|Barre haute d'un treillis, généralement comprimée sous les charges verticales.|The upper member of a truss, usually in compression under gravity loads.
minf|Membrure inférieure|Bottom chord|Barre basse d'un treillis, généralement tendue sous les charges verticales.|The lower member of a truss, usually in tension under gravity loads.
diag|Diagonale|Diagonal member|Barre inclinée d'un treillis qui transmet l'effort tranchant entre les membrures.|An inclined truss bar that transfers shear between the chords.
montant|Montant|Vertical member|Barre verticale d'un treillis entre les deux membrures.|A vertical truss bar between the two chords.
noeud|Nœud|Joint|Point où les barres d'un treillis se rejoignent et où l'on applique de préférence les charges.|The point where truss bars meet and where loads are preferably applied.
""")
def treillis(s):
    g = "treillis "
    bas = [(90, 270), (225, 270), (360, 270), (495, 270), (630, 270)]
    haut = [(225, 150), (360, 150), (495, 150)]
    for a, b in zip(bas, bas[1:]):
        s.line(g + "minf", *a, *b, "#6B7A8F", 8, cap="round")
    for a, b in zip(haut, haut[1:]):
        s.line(g + "msup", *a, *b, "#6B7A8F", 8, cap="round")
    for a, b in [((90, 270), (225, 150)), ((630, 270), (495, 150)), ((225, 150), (360, 270)), ((495, 150), (360, 270))]:
        s.line(g + "diag", *a, *b, "#6B7A8F", 8, cap="round")
    for x in (225, 360, 495):
        s.line(g + "montant", x, 150, x, 270, "#6B7A8F", 8, cap="round")
    for x, y in bas + haut:
        s.circ("noeud", x, y, 7, PAPER, INK, 2.4)
    s += pin(90, 278) + roller(630, 278)
    for x in (225, 360, 495):
        s += arrow(x, 90, x, 140, LOAD, 3.4, 12)
    s.tag("msup", 292, 46, "Membrure supérieure", "Top chord", (292, 148), "middle")
    s.tag("treillis", 90, 46, "Treillis", "Truss", None, "middle")
    s.tag("noeud", 530, 112, "Nœud", "Joint", (498, 147))
    s.tag("diag", 60, 170, "Diagonale", "Diagonal", (154, 213))
    s.tag("montant", 586, 176, "Montant", "Vertical", (497, 200))
    s.tag("minf", 360, 322, "Membrure inférieure", "Bottom chord", (292, 272), "middle")


@scene(RDM, """
portique|Portique|Portal frame|Ossature formée de poteaux et d'une traverse liés rigidement, capable de résister aux efforts horizontaux.|A frame of columns and a beam rigidly connected, able to resist horizontal forces.
traverse|Traverse|Frame beam|Élément horizontal ou incliné qui relie en tête les poteaux d'un portique.|The horizontal or sloping member joining the tops of portal columns.
rigide|Nœud rigide|Rigid joint|Assemblage où les pièces gardent le même angle entre elles et se transmettent des moments.|A connection where members keep the same angle and transfer moments to each other.
arc|Arc|Arch|Structure courbe qui transmet les charges à ses appuis surtout par compression.|A curved structure that carries loads to its supports mainly in compression.
cle|Clé de voûte|Keystone|Pierre placée au sommet d'un arc, posée en dernier, qui bloque les autres.|The stone at the crown of an arch, set last, which locks the others in place.
poussee|Poussée de l'arc|Arch thrust|Effort horizontal que l'arc exerce vers l'extérieur sur ses appuis.|The horizontal outward force an arch applies to its supports.
tirant|Tirant|Tie|Élément tendu qui relie deux points pour les empêcher de s'écarter.|A member in tension linking two points to stop them moving apart.
""")
def portique_arc(s):
    s.line("portique", 70, 120, 70, 280, "#6B7A8F", 12)
    s.line("portique", 270, 120, 270, 280, "#6B7A8F", 12)
    s.line("portique traverse", 64, 120, 276, 120, "#6B7A8F", 14)
    for x in (70, 270):
        s.circ("rigide", x, 120, 11, INK)
    s += ground(46, 96, 280) + ground(246, 296, 280)
    s.arrow(None, 16, 120, 58, 120, LOAD, 4, 12)
    s.path("arc", "M390,270 A150,150 0 0 1 690,270", "#8B867A", 24)
    s.poly("cle", [(526, 108), (554, 108), (548, 136), (532, 136)], "#C9C3B6", INK, 2)
    s.line("tirant", 390, 270, 690, 270, "#374151", 3, "9 5")
    s += pin(390, 272) + roller(690, 272)
    s.arrow("poussee", 390, 316, 340, 316, REBAR, 4, 13)
    s.arrow("poussee", 662, 316, 712, 316, REBAR, 4, 13)
    s.tag("portique", 170, 200, "Portique", "Portal frame", None, "middle")
    s.tag("traverse", 170, 62, "Traverse", "Frame beam", (170, 114), "middle")
    s.tag("rigide", 16, 330, "Nœud rigide", "Rigid joint", (64, 126))
    s.tag("arc", 540, 214, "Arc", "Arch", (452, 150), "middle")
    s.tag("cle", 540, 56, "Clé de voûte", "Keystone", (540, 112), "middle")
    s.tag("tirant", 540, 322, "Tirant", "Tie", (500, 271), "middle")
    s.tag("poussee", 306, 254, "Poussée", "Thrust", (362, 314), "middle")


@scene(RDM, """
continue|Poutre continue|Continuous beam|Poutre d'un seul tenant reposant sur plus de deux appuis.|A single beam resting on more than two supports.
travee|Travée|Bay|Partie d'une poutre ou d'une dalle comprise entre deux appuis successifs.|The part of a beam or slab between two successive supports.
rive|Travée de rive|End span|Travée située à l'extrémité d'une poutre continue.|A span at the end of a continuous beam.
inter|Appui intermédiaire|Intermediate support|Appui situé entre les deux extrémités d'une poutre continue, où le moment est négatif.|A support between the two ends of a continuous beam, where the moment is negative.
neg|Moment négatif|Hogging moment|Moment qui tend la fibre supérieure, typiquement au droit des appuis intermédiaires.|A moment that puts the top fibre in tension, typically over intermediate supports.
pos|Moment positif|Sagging moment|Moment qui tend la fibre inférieure, typiquement au milieu des travées.|A moment that puts the bottom fibre in tension, typically near midspan.
""")
def continue_(s):
    s += udl(72, 648, 46, 76, 17)
    s.rect("continue", 60, 80, 600, 16, CONC)
    s.rect("rive", 66, 80, 196, 16, "none", "none", 0)
    s.rect("travee", 262, 80, 196, 16, "none", "none", 0)
    s += pin(68, 96)
    for x in (262, 458, 652):
        s += roller(x, 96)
    for x in (262, 458):
        s.circ("inter", x, 96, 9, INK)
    s.dim("rive", 68, 146, 262, 146, "L1")
    s.dim("travee", 262, 146, 458, 146, "L2")
    s += L(68, 236, 652, 236, INK, 1.6)
    s.path("pos", "M68,236 Q150,318 232,236 Z", LOAD, 2, "#D6E4F2")
    s.path("pos", "M296,236 Q360,296 424,236 Z", LOAD, 2, "#D6E4F2")
    s.path("pos", "M492,236 Q572,318 652,236 Z", LOAD, 2, "#D6E4F2")
    s.path("neg", "M232,236 Q250,214 262,182 Q274,214 296,236 Z", REBAR, 2, "#F4D4D1")
    s.path("neg", "M424,236 Q446,214 458,182 Q470,214 492,236 Z", REBAR, 2, "#F4D4D1")
    s.txt(150, 262, "+", 20, anchor="middle")
    s.txt(262, 228, "−", 20, anchor="middle")
    s.tag("continue", 360, 24, "Poutre continue", "Continuous beam", (360, 80), "middle")
    s.tag("rive", 120, 182, "Travée de rive", "End span", (165, 148), "middle")
    s.tag("travee", 360, 182, "Travée", "Bay", (360, 148), "middle")
    s.tag("inter", 560, 176, "Appui intermédiaire", "Intermediate support", (462, 100), "middle")
    s.tag("neg", 262, 318, "Moment négatif", "Hogging", (262, 208), "middle")
    s.tag("pos", 480, 320, "Moment positif", "Sagging", (556, 266), "middle")


@scene(RDM, """
contre|Contreventement|Bracing|Ensemble des éléments qui assurent la stabilité d'un bâtiment face aux efforts horizontaux.|The set of elements that keep a building stable against horizontal forces.
croix|Croix de Saint-André|Cross bracing|Deux diagonales croisées qui empêchent un cadre de se déformer.|Two crossed diagonals that stop a frame from distorting.
instab|Instabilité latérale|Sway instability|Basculement d'une ossature qui se déforme en parallélogramme faute de contreventement.|Collapse of a frame that leans into a parallelogram for lack of bracing.
voilec|Voile de contreventement|Bracing wall|Mur en béton armé qui reprend les efforts horizontaux et les conduit aux fondations.|A reinforced concrete wall that takes horizontal forces down to the foundations.
""")
def contreventement(s):
    s += L(240, 20, 240, 344, "#C9C3B4", 1.5, "6 6") + L(480, 20, 480, 344, "#C9C3B4", 1.5, "6 6")
    s += PATH("M55,296V106H175V296", MUTED, 2, dash="6 5")
    s.path("instab", "M55,296L105,112H225L175,296", "#6B7A8F", 8, extra='stroke-linejoin="round"')
    for x, y in [(55, 296), (175, 296), (105, 112), (225, 112)]:
        s += CIRC(x, y, 6, PAPER, INK, 2.4)
    s.arrow("instab", 20, 112, 96, 112, LOAD, 5, 15)
    s += ground(32, 84, 300) + ground(152, 200, 300)
    s += PATH("M300,296V106H420V296", "#6B7A8F", 8)
    s.line("contre croix", 300, 296, 420, 106, "#374151", 6)
    s.line("contre croix", 420, 296, 300, 106, "#374151", 6)
    s.arrow("contre", 250, 106, 294, 106, LOAD, 5, 15)
    s += ground(276, 326, 300) + ground(396, 446, 300)
    s += PATH("M540,296V106H660V296", "#6B7A8F", 8)
    s.beton(546, 110, 108, 186, "contre voilec")
    s.arrow("contre", 490, 106, 534, 106, LOAD, 5, 15)
    s += ground(516, 686, 300)
    s.tag("instab", 120, 52, "Instabilité latérale", "Sway", (140, 110), "middle")
    s.tag("croix", 360, 52, "Croix de Saint-André", "Cross bracing", (360, 200), "middle")
    s.tag("voilec", 600, 52, "Voile", "Bracing wall", (600, 180), "middle")
    s.tag("contre", 360, 332, "Contreventement", "Bracing", None, "middle")
