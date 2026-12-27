"""Sols et géotechnique."""
from dessin import *

SOLS = "Sols et géotechnique"


def legende(s, k, cx, rang, fr, en):
    """Légende centrée en bas d'une case (grille à 2 rangées)."""
    s.tag(k, cx, 148 if rang == 0 else 328, fr, en, None, "middle")


@scene(SOLS, """
talus|Talus|Slope|Surface inclinée d'un terrain, naturelle ou créée par des travaux de terrassement.|An inclined ground surface, natural or formed by earthworks.
crete|Crête de talus|Slope crest|Ligne la plus haute d'un talus, là où la pente commence.|The highest line of a slope, where the incline begins.
pied|Pied de talus|Toe of slope|Partie la plus basse d'un talus, souvent protégée contre l'érosion.|The lowest part of a slope, often protected against erosion.
risberme|Risberme|Berm|Palier horizontal aménagé dans un talus pour améliorer sa stabilité et faciliter l'entretien.|A horizontal bench in a slope that improves stability and gives access for maintenance.
surface|Surface de glissement|Slip surface|Surface le long de laquelle une masse de sol se détache et glisse.|The surface along which a mass of soil breaks away and slides.
glissement|Glissement de terrain|Landslide|Déplacement d'une masse de sol ou de roche le long d'une pente, souvent après de fortes pluies.|The movement of a mass of soil or rock down a slope, often after heavy rain.
pente|Pente d'un talus|Slope ratio|Inclinaison d'un talus. Une pente 3 pour 2 signifie 3 m à l'horizontale pour 2 m de hauteur.|The steepness of a slope. A 3 to 2 slope means 3 m across for 2 m of height.
enroch|Enrochement|Riprap|Gros blocs de pierre posés pour protéger un talus ou une berge contre l'eau.|Large stones placed to protect a slope or bank against water.
geotex|Géotextile|Geotextile|Tissu synthétique placé dans le sol pour séparer, filtrer, drainer ou renforcer.|A synthetic fabric placed in the ground to separate, filter, drain or reinforce.
fosse|Fossé de crête|Crest drain|Fossé en haut d'un talus qui intercepte l'eau avant qu'elle ruisselle sur la pente.|A ditch at the top of a slope that catches water before it runs down the face.
""")
def talus(s):
    s += P([(0, 300), (180, 300), (300, 220), (360, 220), (500, 110), (720, 110), (720, 360), (0, 360)], SOIL, "none", 0)
    if s.h("glissement"):
        s += PATH("M180,300 L300,220 L360,220 L500,110 L590,110 Q500,330 180,300 Z", ACCENT, 2, HL)
    s += L(0, 300, 180, 300, INK, 2) + L(500, 110, 720, 110, INK, 2)
    s.line("talus", 180, 300, 300, 220, INK, 3)
    s.line("risberme", 300, 220, 360, 220, INK, 3)
    s.line("talus", 360, 220, 500, 110, INK, 3)
    s.path("surface", "M590,110 Q500,330 180,300", REBAR, 2.6, "none", "9 5")
    s.arrow("glissement", 476, 180, 414, 230, REBAR, 3, 12)
    s.line("pente", 200, 287, 260, 287, INK, 1.6)
    s.line("pente", 260, 287, 260, 247, INK, 1.6)
    s.txt(230, 302, "3", 13, INK, 700, "middle", "pente")
    s.txt(266, 272, "2", 13, INK, 700, "start", "pente")
    for x in (150, 166, 182, 196):
        s.circ("enroch", x, 296 - max(0, x - 180) // 2, 9, "#9AA0A8")
    s.line("geotex", 130, 310, 208, 310, GREEN, 3, "6 3")
    s.poly("fosse", [(612, 110), (622, 127), (646, 127), (656, 110)], PAPER)
    s.circ("crete", 500, 110, 7, PAPER, INK, 2)
    s.circ("pied", 180, 300, 5, PAPER, INK, 2)
    s.tag("talus", 300, 70, "Talus", "Slope", (434, 162), "middle")
    s.tag("crete", 430, 30, "Crête de talus", "Slope crest", (500, 108), "middle")
    s.tag("fosse", 706, 40, "Fossé de crête", "Crest drain", (640, 126), "end")
    s.tag("risberme", 230, 150, "Risberme", "Berm", (326, 219), "middle")
    s.tag("pied", 80, 230, "Pied de talus", "Toe of slope", (178, 298), "middle")
    s.tag("glissement", 706, 170, "Glissement de terrain", "Landslide", (420, 206), "end")
    s.tag("surface", 706, 268, "Surface de glissement", "Slip surface", (499, 233), "end")
    s.tag("enroch", 70, 336, "Enrochement", "Riprap", (150, 298), "middle")
    s.tag("geotex", 216, 336, "Géotextile", "Geotextile", (168, 310), "middle")
    s.tag("pente", 380, 336, "Pente d'un talus", "Slope ratio", (264, 280), "middle")


@scene(SOLS, """
etude|Étude géotechnique|Site investigation|Ensemble des reconnaissances et des essais qui décrivent le sol avant de concevoir les fondations.|The surveys and tests that describe the ground before the foundations are designed.
vegetale|Terre végétale|Topsoil|Couche superficielle riche en matière organique, à décaper avant de construire.|The organic surface layer, which is stripped before building.
argile|Argile|Clay|Sol très fin et cohérent qui gonfle quand il est mouillé et se rétracte en séchant.|A very fine cohesive soil that swells when wet and shrinks when dry.
limon|Limon (sol)|Silt|Sol aux grains plus fins que le sable et plus gros que l'argile, très sensible à l'eau.|A soil with grains finer than sand and coarser than clay, very sensitive to water.
marne|Marne|Marl|Roche tendre faite d'un mélange d'argile et de calcaire, fréquente au Maroc.|A soft rock made of clay and limestone, common in Morocco.
coupe|Coupe géotechnique|Borehole log|Schéma des couches rencontrées en profondeur, avec leur nature et leurs caractéristiques.|A drawing of the layers met with depth, with their nature and properties.
sondage|Sondage carotté|Core drilling|Forage qui prélève des cylindres de sol ou de roche pour les examiner et les analyser.|Drilling that takes cylinders of soil or rock for inspection and testing.
carotte|Carotte|Core sample|Échantillon cylindrique prélevé par forage dans le sol, la roche ou le béton.|A cylindrical sample cut by drilling from soil, rock or concrete.
penetro|Pénétromètre|Cone penetrometer|Appareil qui enfonce une pointe dans le sol et mesure sa résistance à chaque profondeur.|An instrument that pushes a tip into the ground and measures its resistance with depth.
presso|Pressiomètre|Pressuremeter|Sonde gonflée dans un forage pour mesurer la déformabilité et la résistance du sol en place.|A probe inflated in a borehole to measure the stiffness and strength of the ground.
piezo|Piézomètre|Piezometer|Tube placé dans un forage pour mesurer le niveau ou la pression de l'eau dans le sol.|A tube set in a borehole to measure the level or pressure of ground water.
""")
def sondages(s):
    for k, y1, y2, teinte in (("vegetale", 48, 74, "#8C6A45"), (None, 74, 104, "#D9C7A0"),
                              ("argile", 104, 162, "#C9906F"), ("limon", 162, 208, "#E9D9B4"),
                              ("marne", 208, 276, "#B9C2A6"), (None, 276, 340, ROCK)):
        s.rect(f"coupe etude {k or ''}", 236, y1, 70, y2 - y1, teinte)
    s += R(320, 100, 208, 200, SOIL, "none", 0) + L(320, 100, 528, 100, INK, 2)
    s.rect("sondage etude", 334, 86, 32, 14, ASPHALT)
    s.line("sondage etude", 350, 48, 350, 244, "#374151", 6)
    s.rect("sondage etude", 343, 244, 14, 18, STEEL)
    s.line("penetro etude", 402, 66, 402, 248, "#4B5563", 5)
    s.poly("penetro etude", [(394, 248), (410, 248), (402, 268)], STEEL)
    s += R(442, 100, 18, 172, PAPER)
    s.line("presso etude", 451, 72, 451, 200, "#4B5563", 3)
    s.rect("presso etude", 444, 200, 14, 52, "#E5E7EB", INK, 1.6, 6)
    s.rect("piezo etude", 488, 78, 16, 210, "#FFFFFF")
    s.rect("piezo etude", 490, 196, 12, 90, WATER, LOAD, 1)
    s.rect("carotte", 536, 150, 30, 150, ROCK, INK, 1.6, 3)
    for y in (182, 224, 268):
        s += L(536, y, 566, y + 7, INK, 1.2)
    s.colonne("g", [("vegetale", "Terre végétale", "Topsoil", (240, 61)),
                    ("argile", "Argile", "Clay", (240, 134)),
                    ("limon", "Limon (sol)", "Silt", (240, 186)),
                    ("marne", "Marne", "Marl", (240, 242)),
                    ("coupe", "Coupe géotechnique", "Borehole log", (270, 318))], y0=34, pas=70)
    s.tag("sondage", 372, 22, "Sondage carotté", "Core drilling", (352, 58), "middle")
    s.tag("penetro", 358, 336, "Pénétromètre", "Cone penetrometer", (402, 262), "middle")
    s.tag("presso", 522, 336, "Pressiomètre", "Pressuremeter", (451, 250), "middle")
    s.tag("etude", 706, 30, "Étude géotechnique", "Site investigation", None, "end")
    s.tag("piezo", 706, 112, "Piézomètre", "Piezometer", (503, 130), "end")
    s.tag("carotte", 706, 214, "Carotte", "Core sample", (564, 220), "end")


@scene(SOLS, """
granulo|Analyse granulométrique|Particle size analysis|Essai qui sépare les grains d'un sol ou d'un granulat avec une série de tamis pour connaître leurs proportions.|A test that separates the grains of a soil or aggregate through sieves to find their proportions.
courbe|Courbe granulométrique|Grading curve|Graphique du pourcentage de grains qui passent chaque tamis. Sa forme indique si le matériau est bien gradué.|A graph of the percentage passing each sieve. Its shape shows whether the material is well graded.
atterberg|Limites d'Atterberg|Atterberg limits|Teneurs en eau qui marquent le passage d'un sol fin de l'état solide à l'état plastique puis liquide.|The water contents at which a fine soil changes from solid to plastic and then to liquid.
teneur|Teneur en eau|Water content|Masse d'eau d'un échantillon divisée par la masse de ses grains secs, mesurée après passage à l'étuve.|The mass of water divided by the mass of dry grains, measured after oven drying.
""")
def essais_identification(s):
    s.separations(2, 2)
    for i, rayon in enumerate((6.5, 4.5, 3, 1.8)):
        y = 20 + 26 * i
        s.rect("granulo", 130, y, 100, 22, "#E5E7EB")
        s += L(132, y + 17, 228, y + 17, INK, 1, "3 3")
        for x in range(142, 224, 16):
            s += CIRC(x, y + 16 - rayon, rayon, "#B8A27A", INK, 0.8)
    legende(s, "granulo", 180, 0, "Analyse granulométrique", "Particle size analysis")
    s += L(446, 110, 660, 110, INK, 1.6) + L(446, 110, 446, 18, INK, 1.6)
    s.path("courbe", "M452,106 C500,104 512,88 548,62 S600,24 652,20", LOAD, 3)
    s.txt(438, 30, "%", 13, MUTED, 600, "end")
    s.txt(668, 115, "Ø", 13, MUTED, 600)
    legende(s, "courbe", 540, 0, "Courbe granulométrique", "Grading curve")
    s.rect("atterberg", 110, 282, 140, 16, "#C9CED6")
    s.path("atterberg", "M122,226 Q180,312 238,226 Z", "#8A6A45", 2, "#C9906F")
    s += PATH("M174,226 L180,262 L186,226 Z", INK, 1.4, PAPER)
    s += L(238, 226, 262, 200, "#4B5563", 6)
    legende(s, "atterberg", 180, 1, "Limites d'Atterberg", "Atterberg limits")
    s.rect("teneur", 448, 196, 116, 100, "#D1D5DB", INK, 1.6, 6)
    s.rect("teneur", 462, 214, 70, 62, "#FFFFFF")
    s += R(476, 254, 42, 14, "#C9906F") + CIRC(548, 218, 6, INK) + CIRC(548, 240, 6, INK)
    s.rect("teneur", 590, 280, 76, 16, "#9CA3AF")
    s += R(606, 270, 44, 8, "#E5E7EB") + R(614, 252, 28, 18, "#C9906F")
    s.txt(497, 190, "105 °C", 13, INK, 700, "middle", "teneur")
    legende(s, "teneur", 540, 1, "Teneur en eau", "Water content")


@scene(SOLS, """
proctor|Essai Proctor|Proctor test|Essai qui compacte un sol dans un moule avec une dame, à différentes teneurs en eau.|A test that compacts soil in a mould with a rammer at several water contents.
optimum|Optimum Proctor|Optimum water content|Teneur en eau pour laquelle le compactage donne la plus forte densité sèche.|The water content at which compaction gives the highest dry density.
direct|Cisaillement direct|Direct shear test|Essai qui cisaille un échantillon dans une boîte en deux parties pour mesurer la cohésion et l'angle de frottement.|A test that shears a sample in a split box to measure cohesion and friction angle.
oedo|Essai œdométrique|Oedometer test|Compression d'un échantillon sans déformation latérale, qui permet de prévoir le tassement.|Compression of a laterally confined sample, used to predict settlement.
cbr|Essai CBR|California bearing ratio|Essai de poinçonnement qui mesure la portance d'un sol destiné à une chaussée.|A penetration test that measures the bearing capacity of a road subgrade.
densite|Masse volumique sèche|Dry density|Masse des grains secs par unité de volume de sol. Elle sert à juger la qualité du compactage.|The mass of dry grains per unit volume of soil, used to judge compaction.
""")
def essais_mecaniques(s):
    s.separations(3, 2)
    s.rect("proctor", 90, 62, 60, 56, "#E5E7EB")
    s += R(94, 82, 52, 34, SOIL)
    s.rect("proctor", 106, 46, 28, 20, "#4B5563")
    s.line("proctor", 120, 14, 120, 46, "#4B5563", 6)
    s += arrow(164, 24, 164, 70, REBAR, 3, 10)
    legende(s, "proctor", 120, 0, "Essai Proctor", "Proctor test")
    s += L(306, 110, 440, 110, INK, 1.6) + L(306, 110, 306, 16, INK, 1.6)
    s.path("optimum", "M316,100 Q362,-10 430,92", LOAD, 2.6)
    s.line("optimum", 368, 46, 368, 110, ACCENT_DARK, 2, "5 4")
    s.circ("optimum", 368, 46, 6, REBAR)
    s.txt(434, 124, "w", 13, MUTED, 600, "middle", italic=True)
    s.txt(312, 24, "ρd", 13, MUTED, 600)
    legende(s, "optimum", 360, 0, "Optimum Proctor", "Optimum water content")
    s.rect("direct", 556, 44, 104, 30, "#C9CED6")
    s.rect("direct", 574, 74, 104, 30, "#C9CED6")
    s += R(574, 56, 70, 36, SOIL) + L(548, 74, 690, 74, REBAR, 2, "6 4")
    s.arrow("direct", 516, 59, 552, 59, REBAR, 3, 10)
    s.arrow("direct", 716, 89, 682, 89, REBAR, 3, 10)
    s.arrow("direct", 609, 14, 609, 42, LOAD, 3, 10)
    legende(s, "direct", 600, 0, "Cisaillement direct", "Direct shear test")
    s.rect("oedo", 80, 224, 80, 62, "#9CA3AF")
    s += R(90, 244, 60, 34, "#C9906F") + R(90, 278, 60, 8, ROCK)
    s.rect("oedo", 90, 230, 60, 14, "#E5E7EB")
    s.arrow("oedo", 120, 190, 120, 230, LOAD, 3.4, 11)
    legende(s, "oedo", 120, 1, "Essai œdométrique", "Oedometer test")
    s.rect("cbr", 322, 238, 76, 56, "#E5E7EB")
    s += R(326, 250, 68, 40, SOIL)
    s.rect("cbr", 348, 212, 24, 44, "#4B5563")
    s.arrow("cbr", 360, 184, 360, 212, LOAD, 3.4, 11)
    legende(s, "cbr", 360, 1, "Essai CBR", "California bearing ratio")
    s.rect("densite", 558, 218, 80, 74, SOIL)
    for x, y in ((574, 236), (602, 232), (624, 244), (586, 258), (614, 266), (574, 278), (630, 280), (600, 282)):
        s.circ("densite", x, y, 8, "#B8A27A")
    s.txt(652, 250, "m / V", 14, INK, 700, "start", "densite")
    legende(s, "densite", 600, 1, "Masse volumique sèche", "Dry density")


@scene(SOLS, """
coulomb|Droite de Coulomb|Mohr Coulomb line|Droite qui donne la résistance au cisaillement d'un sol selon la contrainte normale : τ = c + σ tan φ.|The line giving soil shear strength against normal stress: τ = c + σ tan φ.
mohr|Cercle de Mohr|Mohr circle|Cercle qui représente les contraintes en un point pour toutes les orientations de facette.|A circle showing the stresses at a point for every orientation of the plane.
cohesion|Cohésion|Cohesion|Résistance au cisaillement qu'un sol garde sans contrainte de compression, surtout dans les argiles.|The shear strength a soil keeps with no confining stress, found mainly in clays.
phi|Angle de frottement interne|Friction angle|Angle qui mesure le frottement entre les grains d'un sol. Il est élevé pour les sables et les graviers.|The angle measuring friction between soil grains. It is high for sands and gravels.
porosite|Porosité|Porosity|Part du volume total d'un sol occupée par les vides.|The fraction of the total soil volume taken up by voids.
indice|Indice des vides|Void ratio|Volume des vides divisé par le volume des grains solides.|The volume of voids divided by the volume of solid grains.
saturation|Degré de saturation|Degree of saturation|Part des vides du sol remplie par l'eau. Il vaut 100 % pour un sol saturé.|The share of the voids filled with water. It is 100 % for a saturated soil.
""")
def mecanique_sols(s):
    s += arrow(50, 290, 346, 290, INK, 1.6, 9) + arrow(50, 290, 50, 62, INK, 1.6, 9)
    s.txt(346, 310, "σ", 15, INK, 700, "middle")
    s.txt(36, 70, "τ", 15, INK, 700, "end")
    s.path("mohr", "M96,290 A104,104 0 0 1 304,290", LOAD, 2.4)
    s.line("coulomb", 50, 250, 322, 109, REBAR, 3)
    s.dim("cohesion", 38, 250, 38, 290, "c", -13, 5)
    s += L(50, 250, 170, 250, MUTED, 1.2, "5 4")
    s.path("phi", "M130,250 A80,80 0 0 0 121,213", INK, 2)
    s.txt(140, 236, "φ", 15, INK, 700, "start", "phi")
    s.rect("porosite indice saturation", 442, 62, 100, 70, "#FFFFFF")
    s.rect("porosite indice saturation", 442, 132, 100, 68, WATER)
    s.rect("indice", 442, 200, 100, 98, "#CBAF7A")
    s.txt(492, 102, "Air", 15, INK, 700, "middle")
    s.txt(492, 172, "Eau", 15, INK, 700, "middle")
    s.txt(492, 254, "Grains", 15, INK, 700, "middle")
    s.dim("porosite indice", 430, 62, 430, 200, "Vv", -16, 5)
    s.dim("indice", 430, 200, 430, 298, "Vs", -16, 5)
    s.dim("porosite", 388, 62, 388, 298, "V", -13, 5)
    s.tag("phi", 14, 30, "Angle de frottement interne", "Friction angle", (126, 228))
    s.tag("coulomb", 278, 70, "Droite de Coulomb", "Mohr Coulomb line", (306, 117), "middle")
    s.tag("cohesion", 70, 330, "Cohésion", "Cohesion", (39, 280), "middle")
    s.tag("mohr", 250, 330, "Cercle de Mohr", "Mohr circle", (288, 236), "middle")
    s.tag("porosite", 706, 52, "Porosité", "Porosity", (542, 90), "end")
    s.tag("saturation", 706, 148, "Degré de saturation", "Degree of saturation", (530, 168), "end")
    s.tag("indice", 706, 248, "Indice des vides", "Void ratio", (542, 232), "end")


@scene(SOLS, """
tassement|Tassement|Settlement|Enfoncement du sol, et de l'ouvrage posé dessus, sous l'effet des charges.|The sinking of the ground, and the structure on it, under load.
diff|Tassement différentiel|Differential settlement|Tassement inégal entre deux points d'un ouvrage, cause fréquente de fissures.|Uneven settlement between two points of a structure, a common cause of cracks.
consol|Consolidation|Consolidation|Tassement lent d'un sol fin saturé à mesure que l'eau en est chassée.|The slow settlement of a saturated fine soil as water is squeezed out.
interst|Pression interstitielle|Pore water pressure|Pression de l'eau contenue dans les vides du sol.|The pressure of the water held in the soil voids.
effective|Contrainte effective|Effective stress|Part de la contrainte portée par les grains : contrainte totale moins pression de l'eau.|The part of stress carried by the grains: total stress minus water pressure.
liquef|Liquéfaction|Liquefaction|Perte brutale de résistance d'un sable saturé pendant un séisme. Il se comporte alors comme un liquide.|A sudden loss of strength of saturated sand in an earthquake, so it behaves like a liquid.
""")
def comportement_sols(s):
    s.separations(3, 2)
    s += R(20, 90, 200, 34, SOIL, "none", 0) + L(20, 90, 220, 90, INK, 2)
    s += R(96, 30, 48, 60, "none", MUTED, 1.2, 0, 'stroke-dasharray="5 4"')
    s.rect("tassement", 104, 58, 32, 34, CONC)
    s.rect("tassement", 80, 92, 80, 18, CONC)
    s.dim("tassement", 180, 90, 180, 110, "s", 13, 5)
    legende(s, "tassement", 120, 0, "Tassement", "Settlement")
    s += R(260, 96, 200, 28, SOIL, "none", 0)
    s += L(268, 96, 340, 96, INK, 2) + L(380, 114, 452, 114, INK, 2)
    s.poly("diff", [(286, 34), (430, 52), (430, 66), (286, 48)], CONC)
    s.rect("diff", 290, 48, 18, 48, CONC)
    s.rect("diff", 408, 62, 18, 52, CONC)
    s.dim("diff", 450, 96, 450, 114, "Δs", 14, 4)
    s += PATH("M338,42 l8,14 -6,8 9,16", REBAR, 2)
    legende(s, "diff", 360, 0, "Tassement différentiel", "Differential settlement")
    s += R(500, 30, 200, 24, SOIL)
    s.rect("consol", 500, 54, 200, 56, "#C9906F")
    s += R(500, 110, 200, 14, SOIL)
    for x in (540, 600, 660):
        s.arrow("consol", x, 76, x, 40, LOAD, 2.4, 9)
        s.arrow("consol", x, 90, x, 122, LOAD, 2.4, 9)
    legende(s, "consol", 600, 0, "Consolidation", "Consolidation")
    s += R(60, 196, 120, 100, WATER)
    for x, y in ((86, 222), (146, 222), (116, 248), (86, 272), (146, 272)):
        s += CIRC(x, y, 19, "#CBAF7A")
    for x1, y1, x2, y2 in ((116, 214, 116, 200), (108, 222, 94, 222), (124, 222, 138, 222),
                           (116, 282, 116, 294), (84, 248, 68, 248), (148, 248, 164, 248)):
        s.arrow("interst", x1, y1, x2, y2, LOAD, 2.4, 8)
    legende(s, "interst", 120, 1, "Pression interstitielle", "Pore water pressure")
    for x, y in ((330, 224), (372, 224), (351, 260), (393, 260)):
        s += CIRC(x, y, 22, "#CBAF7A")
    for x1, y1, x2, y2 in ((330, 184, 330, 204), (372, 184, 372, 204), (329, 298, 343, 279), (418, 298, 402, 279)):
        s.arrow("effective", x1, y1, x2, y2, REBAR, 3, 10)
    for x, y in ((351, 224), (340, 242), (362, 242), (383, 242), (372, 260)):
        s.circ("effective", x, y, 5, REBAR)
    legende(s, "effective", 360, 1, "Contrainte effective", "Effective stress")
    s.rect("liquef", 500, 252, 200, 46, SOIL, "none", 0)
    for y in (268, 286):
        s.path("liquef", f"M512,{y} q11,-9 22,0 t22,0 t22,0 t22,0 t22,0 t22,0 t22,0 t22,0", LOAD, 1.6)
    s.poly("liquef", [(566, 196), (626, 210), (606, 290), (546, 276)], CONC)
    for x, y in ((578, 212), (604, 218), (570, 240), (596, 246)):
        s += R(x, y, 12, 14, GLASS, INK, 1, 0, f'transform="rotate(13 {x} {y})"')
    legende(s, "liquef", 600, 1, "Liquéfaction", "Liquefaction")


@scene(SOLS, """
dynamique|Compactage dynamique|Dynamic compaction|Amélioration d'un sol par la chute répétée d'une masse lourde depuis une grue.|Improving ground by repeatedly dropping a heavy weight from a crane.
ballast|Colonnes ballastées|Stone columns|Colonnes de gravier compacté dans un sol mou pour augmenter sa portance et aider son drainage.|Columns of compacted gravel in soft ground that raise bearing capacity and help drainage.
precharge|Préchargement|Preloading|Remblai temporaire posé sur un sol mou pour provoquer les tassements avant de construire.|A temporary fill placed on soft ground to cause settlement before building.
drains|Drains verticaux|Vertical drains|Bandes ou colonnes drainantes qui raccourcissent le trajet de l'eau et accélèrent la consolidation.|Drainage strips or columns that shorten the water path and speed consolidation.
injection|Injection des sols|Ground grouting|Introduction d'un coulis sous pression dans le sol pour remplir les vides et le renforcer.|Pumping grout under pressure into the ground to fill voids and strengthen it.
jet|Jet grouting|Jet grouting|Jet à très haute pression qui casse le sol et le mélange à un coulis pour former des colonnes solides.|A very high pressure jet that breaks up soil and mixes it with grout to form solid columns.
""")
def amelioration(s):
    s.separations(3, 2)
    for x0 in (20, 260, 500):
        for y0 in (76, 250):
            s += R(x0, y0, 200, 48, SOIL, "none", 0) + L(x0, y0, x0 + 200, y0, INK, 2)
    s += L(40, 76, 100, 12, "#4B5563", 5) + L(100, 12, 130, 28, "#4B5563", 2)
    s.rect("dynamique", 112, 28, 40, 28, "#374151")
    s.arrow("dynamique", 164, 26, 164, 68, REBAR, 3, 10)
    s.path("dynamique", "M104,88 q28,16 56,0 M96,102 q36,20 72,0", ACCENT_DARK, 1.6)
    legende(s, "dynamique", 120, 0, "Compactage dynamique", "Dynamic compaction")
    s.rect("ballast", 290, 56, 140, 20, CONC)
    for x in (304, 348, 392):
        s.rect("ballast", x, 76, 24, 48, "#E5E2DA")
        for dx, dy in ((7, 10), (16, 20), (8, 30), (17, 40)):
            s.circ("ballast", x + dx, 76 + dy, 4.5, "#9CA3AF")
    legende(s, "ballast", 360, 0, "Colonnes ballastées", "Stone columns")
    s.poly("precharge", [(520, 76), (556, 34), (644, 34), (680, 76)], "#D9C7A0")
    for x in (565, 600, 635):
        s.arrow("precharge", x, 46, x, 72, LOAD, 2.4, 8)
    legende(s, "precharge", 600, 0, "Préchargement", "Preloading")
    s += R(50, 236, 140, 14, "#D9C7A0")
    for x in (64, 92, 120, 148, 176):
        s.line("drains", x, 244, x, 296, LOAD, 3, "8 3")
        s.arrow("drains", x, 236, x, 208, LOAD, 2, 8)
    legende(s, "drains", 120, 1, "Drains verticaux", "Vertical drains")
    s.line("injection", 360, 206, 360, 278, "#374151", 6)
    s.rect("injection", 342, 196, 36, 14, "#6B7280")
    for x, y, r in ((360, 282, 14), (342, 272, 9), (380, 274, 10), (348, 290, 7), (374, 290, 8)):
        s.circ("injection", x, y, r, "#B8B2A6")
    legende(s, "injection", 360, 1, "Injection des sols", "Ground grouting")
    s.line("jet", 600, 190, 600, 280, "#374151", 6)
    s.rect("jet", 578, 254, 44, 42, "#B8B2A6", INK, 1.4, 10)
    for y in (262, 276):
        s.arrow("jet", 600, y, 570, y, LOAD, 2.6, 9)
        s.arrow("jet", 600, y, 630, y, LOAD, 2.6, 9)
    s.rect("jet", 530, 250, 24, 48, "#B8B2A6", INK, 1.4, 8)
    legende(s, "jet", 600, 1, "Jet grouting", "Jet grouting")
