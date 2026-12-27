"""Bâtiment : façade, maçonnerie, toitures, planchers."""
from dessin import *

BAT = "Bâtiment et second œuvre"
BOIS_F = "#8A5A2B"


@scene(BAT, """
chainage_h|Chaînage horizontal|Ring beam|Ceinture en béton armé à chaque niveau qui relie les murs entre eux et limite les fissures.|A reinforced concrete band at each level that ties the walls together and limits cracking.
chainage_v|Chaînage vertical|Tie column|Petit poteau en béton armé coulé aux angles et aux croisements des murs en maçonnerie.|A small reinforced concrete column cast at corners and wall junctions in masonry.
linteau|Linteau|Lintel|Élément porteur au-dessus d'une porte ou d'une fenêtre qui reprend la maçonnerie située au-dessus.|A bearing member above a door or window that carries the masonry over the opening.
allege|Allège|Apron wall|Partie du mur située sous une fenêtre.|The part of a wall below a window.
appui|Appui de fenêtre|Window sill|Pièce en bas d'une fenêtre, inclinée vers l'extérieur pour rejeter l'eau.|The piece at the foot of a window, sloped outwards to shed water.
trumeau|Trumeau|Pier between openings|Partie de mur comprise entre deux ouvertures voisines.|The section of wall between two neighbouring openings.
tableau|Tableau d'une baie|Window reveal|Face latérale de l'épaisseur du mur dans une ouverture.|The side face of the wall thickness inside an opening.
balcon|Balcon en console|Cantilever balcony|Plateforme en saillie encastrée dans le plancher, sans appui à son extrémité.|A projecting platform fixed into the floor with no support at its outer end.
porte_faux|Porte-à-faux|Overhang|Partie d'une structure qui dépasse de son appui sans être soutenue au bout.|A part of a structure projecting beyond its support with nothing under its end.
acrotere|Acrotère|Parapet|Petit mur au bord d'une toiture-terrasse qui protège l'étanchéité et peut servir de garde-corps.|A low wall at the edge of a flat roof that protects the waterproofing and may act as a guard.
soubassement|Soubassement|Plinth|Partie basse d'un mur, près du sol, protégée contre l'humidité et les chocs.|The lower part of a wall near the ground, protected against damp and knocks.
joint_dil|Joint de dilatation|Expansion joint|Coupure volontaire d'un ouvrage qui permet les mouvements dus à la température sans fissurer.|A deliberate gap in a structure that allows thermal movement without cracking.
""")
def facade(s):
    s += ground(130, 620, 320) + R(150, 60, 42, 260, BRICK)
    s.line("joint_dil", 196, 40, 196, 320, REBAR, 4, "9 4")
    s += R(200, 60, 320, 260, BRICK)
    s.rect("trumeau", 320, 90, 64, 78, BRICK)
    for y in (60, 186):
        s.rect("chainage_h", 200, y, 320, 12, CONC)
    for x in (200, 508):
        s.rect("chainage_v", x, 60, 12, 260, CONC)
    for x, y, h in ((240, 96, 66), (392, 96, 66), (240, 222, 60)):
        s += R(x, y, 72, h, GLASS) + L(x + 36, y, x + 36, y + h, INK, 1.2)
        s.rect("appui", x - 4, y + h, 80, 7, STEEL)
    s += R(400, 222, 56, 98, WOOD)
    for x, y, w in ((232, 86, 88), (384, 86, 88), (232, 212, 88), (392, 212, 72)):
        s.rect("linteau", x, y, w, 10, CONC)
    s.rect("allege", 240, 169, 72, 17, "#E7C9B5")
    s.rect("allege", 240, 289, 72, 31, "#E7C9B5")
    s.line("tableau", 463, 96, 463, 162, "#7C5E2A", 4)
    s += R(212, 52, 296, 8, CONC)
    for x in (200, 506):
        s.rect("acrotere", x, 36, 14, 24, CONC)
    for x, w in ((212, 188), (456, 52)):
        s.rect("soubassement", x, 304, w, 16, "#9CA3AF")
    for x in range(532, 600, 16):
        s.line("balcon porte_faux", x, 162, x, 186, "#374151", 2)
    s.line("balcon porte_faux", 520, 162, 596, 162, "#374151", 3)
    s.rect("balcon porte_faux", 520, 186, 76, 12, CONC)
    s.colonne("g", [("joint_dil", "Joint de dilatation", "Expansion joint", (196, 52)),
                    ("linteau", "Linteau", "Lintel", (236, 90)),
                    ("chainage_v", "Chaînage vertical", "Tie column", (206, 130)),
                    ("appui", "Appui de fenêtre", "Window sill", (240, 165)),
                    ("allege", "Allège", "Apron wall", (252, 178)),
                    ("soubassement", "Soubassement", "Plinth", (232, 312))])
    s.tag("acrotere", 706, 30, "Acrotère", "Parapet", (514, 40), "end")
    s.tag("tableau", 706, 88, "Tableau d'une baie", "Window reveal", (464, 130), "end")
    s.tag("trumeau", 706, 138, "Trumeau", "Pier between openings", (370, 130), "end")
    s.tag("chainage_h", 706, 240, "Chaînage horizontal", "Ring beam", (498, 194), "end")
    s.tag("balcon", 706, 286, "Balcon en console", "Cantilever balcony", (548, 198), "end")
    s.tag("porte_faux", 706, 332, "Porte-à-faux", "Overhang", (592, 194), "end")


@scene(BAT, """
brique|Brique creuse|Hollow brick|Brique en terre cuite percée de trous, légère et isolante, très utilisée au Maroc.|A fired clay brick with holes, light and insulating, widely used in Morocco.
parpaing|Parpaing|Concrete block|Bloc creux en béton utilisé pour monter des murs.|A hollow concrete block used to build walls.
joint_h|Joint horizontal|Bed joint|Couche de mortier entre deux rangées de briques ou de blocs.|The mortar layer between two courses of bricks or blocks.
joint_v|Joint vertical|Head joint|Mortier entre deux briques voisines d'une rangée. On le décale d'une rangée à l'autre.|The mortar between two neighbouring bricks, offset from one course to the next.
assise|Assise|Course|Rangée horizontale d'éléments de maçonnerie.|A horizontal row of masonry units.
harpage|Harpage|Toothing|Briques d'extrémité laissées en dents pour lier plus tard deux murs.|Bricks left in a toothed pattern at a wall end so another wall can bond into it.
boutisse|Boutisse|Header|Brique posée en travers du mur, dont on voit le petit côté.|A brick laid across the wall, showing its short end.
panneresse|Panneresse|Stretcher|Brique posée dans la longueur du mur, dont on voit le grand côté.|A brick laid along the wall, showing its long side.
""")
def appareil(s):
    for i in range(6):
        y = 68 + 30 * i
        fin = 500 if i % 2 == 0 else 468
        s += R(220, y - 2, fin - 220, 30, "#D9D4C6", "none", 0)
        pas = 32 if i == 4 else 64
        x, n = 220, 0
        debut = 32 if i % 2 and i != 4 else pas
        while x < fin - 4:
            larg = min(debut if n == 0 else pas, fin - x) - 4
            cles = []
            if i == 2:
                cles.append("assise")
            if i == 4:
                cles.append("boutisse")
            if i == 0 and n == 1:
                cles.append("panneresse")
            if i % 2 == 0 and x + larg > 468:
                cles.append("harpage")
            s.rect(" ".join(cles), x, y, larg, 26, "#D99A78")
            x += larg + 4
            n += 1
    s.line("joint_h", 220, 156, 468, 156, "#8A8270", 4)
    s.line("joint_v", 314, 98, 314, 124, "#8A8270", 5)
    s.rect("brique", 228, 276, 92, 52, "#D99A78")
    for x in (240, 266, 292):
        for y in (283, 307):
            s += R(x, y, 16, 14, PAPER, INK, 1)
    s.rect("parpaing", 392, 276, 104, 52, "#BFC3C9")
    for x in (400, 431, 462):
        s += R(x, 284, 24, 36, PAPER, INK, 1)
    s.tag("panneresse", 14, 30, "Panneresse", "Stretcher", (312, 76))
    s.tag("joint_v", 14, 90, "Joint vertical", "Head joint", (314, 112))
    s.tag("assise", 14, 148, "Assise", "Course", (224, 141))
    s.tag("joint_h", 14, 208, "Joint horizontal", "Bed joint", (232, 156))
    s.tag("brique", 14, 302, "Brique creuse", "Hollow brick", (232, 300))
    s.tag("harpage", 706, 40, "Harpage", "Toothing", (492, 78), "end")
    s.tag("boutisse", 706, 178, "Boutisse", "Header", (450, 201), "end")
    s.tag("parpaing", 706, 302, "Parpaing", "Concrete block", (492, 300), "end")


@scene(BAT, """
gobetis|Gobetis|Spatterdash coat|Première couche d'enduit, fluide et projetée, qui accroche les couches suivantes.|The first thin thrown coat of render that gives grip to the next layers.
corps|Corps d'enduit|Float coat|Deuxième couche d'enduit, la plus épaisse, qui dresse le mur et le rend plan.|The second and thickest render layer that levels the wall.
finition|Enduit de finition|Finish coat|Dernière couche mince qui donne au mur son aspect.|The thin last coat that gives the wall its appearance.
double|Mur double|Cavity wall|Mur fait de deux parois séparées par un vide ou un isolant.|A wall of two leaves separated by a gap or insulation.
lame|Lame d'air|Air gap|Espace d'air entre deux parois qui améliore l'isolation et coupe l'humidité.|The air space between two leaves that improves insulation and stops damp.
refend|Mur de refend|Internal bearing wall|Mur porteur intérieur qui reprend les charges des planchers.|An internal wall that carries floor loads.
cloison|Cloison|Partition wall|Paroi mince non porteuse qui sépare deux pièces.|A thin non bearing wall dividing rooms.
""")
def parois(s):
    s.rect("finition", 214, 40, 8, 280, "#F5E6CC")
    s.rect("corps", 222, 40, 26, 280, "#D8D3C8")
    s.rect("gobetis", 248, 40, 8, 280, "#9CA3AF")
    s += R(256, 40, 44, 280, BRICK)
    s.colonne("g", [("finition", "Enduit de finition", "Finish coat", (218, 90)),
                    ("corps", "Corps d'enduit", "Float coat", (235, 180)),
                    ("gobetis", "Gobetis", "Spatterdash coat", (252, 270))], y0=60, pas=110)
    s.rect("double", 400, 24, 26, 160, BRICK)
    s.rect("lame", 426, 24, 22, 160, "#E6F2FA", "none", 0)
    s.rect("double", 448, 24, 26, 160, BRICK)
    s += R(362, 222, 180, 118, "#FFFFFF", INK, 8)
    s.line("refend", 450, 222, 450, 340, INK, 9)
    s.line("cloison", 450, 276, 542, 276, INK, 3)
    s.txt(406, 285, "Séjour", 13, MUTED, 500, "middle")
    s.tag("double", 706, 48, "Mur double", "Cavity wall", (470, 60), "end")
    s.tag("lame", 706, 130, "Lame d'air", "Air gap", (438, 130), "end")
    s.tag("cloison", 706, 236, "Cloison", "Partition wall", (520, 276), "end")
    s.tag("refend", 706, 322, "Mur de refend", "Internal bearing wall", (450, 320), "end")


@scene(BAT, """
toiture|Toiture-terrasse|Flat roof|Toiture presque horizontale, avec une légère pente, qui demande une étanchéité continue.|A nearly level roof with a slight fall that needs continuous waterproofing.
pente|Forme de pente|Screed to falls|Béton léger ou mortier qui donne la pente nécessaire à l'écoulement de l'eau.|A lightweight screed giving the fall needed to drain water.
pare|Pare-vapeur|Vapour barrier|Film posé sous l'isolant pour empêcher la vapeur d'eau intérieure de s'y condenser.|A film under the insulation that stops indoor vapour condensing in it.
isolant|Isolant thermique|Thermal insulation|Matériau qui freine les échanges de chaleur entre l'intérieur et l'extérieur.|A material that slows heat exchange between inside and outside.
etanch|Étanchéité|Waterproofing|Membrane, souvent bitumineuse, qui empêche l'eau de traverser la toiture.|A membrane, often bituminous, that stops water passing through the roof.
protection|Protection gravillonnée|Gravel ballast|Lit de gravillons qui protège l'étanchéité du soleil et des chocs.|A gravel layer protecting the waterproofing from sun and knocks.
releve|Relevé d'étanchéité|Upstand|Remontée verticale de l'étanchéité le long des acrotères et des murs.|The waterproofing turned up against parapets and walls.
couvertine|Couvertine|Coping|Pièce qui coiffe le dessus d'un acrotère pour empêcher l'eau d'y pénétrer.|A cap on top of a parapet that keeps water out.
solin|Solin|Flashing|Bande qui assure l'étanchéité à la jonction d'une toiture et d'un mur.|A strip sealing the junction between a roof and a wall.
naissance|Naissance d'eaux pluviales|Rainwater outlet|Ouverture qui recueille l'eau de la terrasse et l'envoie dans la descente.|The opening that collects roof water and sends it to the downpipe.
trop|Trop-plein|Overflow|Orifice de secours qui évacue l'eau si l'évacuation normale est bouchée.|An emergency opening that lets water out if the normal drain is blocked.
""")
def toiture_terrasse(s):
    s.rect("toiture", 212, 262, 308, 28, CONC)
    s.rect("toiture", 182, 130, 30, 160, CONC)
    s.poly("pente toiture", [(212, 262), (212, 232), (520, 250), (520, 262)], "#CFC8B8")
    s.poly("isolant toiture", [(212, 204), (520, 222), (520, 249), (212, 231)], "#FCE7A2")
    s.line("pare toiture", 212, 232, 520, 250, "#7C3AED", 3)
    s.line("etanch toiture", 212, 203, 520, 221, "#111827", 5)
    s.line("releve etanch toiture", 215, 205, 215, 156, "#111827", 5)
    for x in range(226, 480, 15):
        s.circ("protection toiture", x, round(196 + (x - 212) * 18 / 308), 6.5, "#B8B2A6")
    s.poly("couvertine", [(174, 132), (174, 122), (220, 118), (220, 128)], STEEL)
    s.poly("solin", [(212, 148), (226, 148), (212, 168)], STEEL)
    s.rect("naissance", 484, 216, 18, 100, "#6B7280")
    s.line("trop", 170, 186, 215, 186, "#6B7280", 9)
    s.tag("toiture", 360, 60, "Toiture-terrasse", "Flat roof", None, "middle")
    s.tag("couvertine", 14, 56, "Couvertine", "Coping", (180, 126))
    s.tag("solin", 14, 104, "Solin", "Flashing", (218, 154))
    s.tag("releve", 14, 152, "Relevé d'étanchéité", "Upstand", (214, 176))
    s.tag("trop", 14, 238, "Trop-plein", "Overflow", (174, 186))
    s.colonne("d", [("protection", "Protection gravillonnée", "Gravel ballast", (466, 208)),
                    ("etanch", "Étanchéité", "Waterproofing", (508, 221)),
                    ("isolant", "Isolant thermique", "Thermal insulation", (516, 234)),
                    ("pare", "Pare-vapeur", "Vapour barrier", (512, 250)),
                    ("pente", "Forme de pente", "Screed to falls", (446, 258))], y0=112, pas=50)
    s.tag("naissance", 350, 334, "Naissance d'eaux pluviales", "Rainwater outlet", (486, 308), "middle")


@scene(BAT, """
charpente|Charpente|Roof structure|Ossature en bois ou en métal qui supporte la couverture du toit.|The timber or steel frame that supports the roof covering.
ferme|Ferme|Roof truss|Assemblage triangulé qui porte les pannes et franchit la largeur du bâtiment.|A triangulated frame carrying the purlins across the width of the building.
arbaletrier|Arbalétrier|Principal rafter|Pièce inclinée d'une ferme qui suit la pente du toit.|The sloping member of a truss that follows the roof pitch.
entrait|Entrait|Tie beam|Pièce horizontale d'une ferme qui empêche les arbalétriers de s'écarter.|The horizontal member that stops the rafters spreading.
poincon|Poinçon|King post|Pièce verticale au centre d'une ferme, entre le faîtage et l'entrait.|The central vertical member between the ridge and the tie beam.
contrefiche|Contrefiche|Roof strut|Pièce oblique qui soutient l'arbalétrier et réduit sa portée.|A sloping brace that supports the rafter and shortens its span.
panne|Panne|Purlin|Poutre horizontale posée sur les fermes, qui porte les chevrons.|A horizontal beam on the trusses that carries the rafters.
chevron|Chevron|Common rafter|Pièce inclinée fixée sur les pannes qui reçoit les liteaux.|A sloping timber on the purlins that carries the battens.
liteau|Liteau|Tile batten|Petite latte horizontale sur laquelle on accroche les tuiles.|A small horizontal lath on which tiles are hung.
tuile|Tuile|Roof tile|Élément en terre cuite ou en béton qui forme la couverture du toit.|A fired clay or concrete piece forming the roof covering.
faitage|Faîtage|Ridge|Ligne la plus haute d'un toit, à la rencontre de deux versants.|The highest line of a roof where two slopes meet.
egout|Égout du toit|Eaves|Bord bas d'un versant par où l'eau s'écoule.|The lower edge of a roof slope where water runs off.
gouttiere|Gouttière|Gutter|Canal au bas du toit qui recueille l'eau de pluie.|A channel at the eaves that collects rainwater.
descente_p|Descente pluviale|Downpipe|Tuyau vertical qui conduit l'eau de la gouttière vers le sol.|A vertical pipe carrying water from the gutter to the ground.
noue|Noue|Roof valley|Angle rentrant où se rejoignent deux versants et où l'eau se concentre.|The internal angle where two roof slopes meet and water gathers.
aretier|Arêtier|Roof hip|Angle saillant où se rejoignent deux versants d'un toit.|The external angle where two roof slopes meet.
""")
def toiture_pente(s):
    s += R(212, 254, 18, 86, BRICK) + R(490, 254, 18, 86, BRICK)
    for cles, x1, y1, x2, y2, sw in (("entrait", 214, 250, 506, 250, 9), ("arbaletrier", 214, 250, 360, 120, 9),
                                     ("arbaletrier", 506, 250, 360, 120, 9), ("poincon", 360, 122, 360, 250, 8),
                                     ("contrefiche", 360, 240, 290, 182, 6), ("contrefiche", 360, 240, 430, 182, 6)):
        s.line(f"{cles} ferme charpente", x1, y1, x2, y2, BOIS_F, sw)
    for x, y in ((250, 196), (312, 141), (396, 141), (458, 196), (354, 94)):
        s.rect("panne charpente", x, y, 12, 12, "#C08A4E")
    s.line("chevron charpente", 194, 244, 360, 96, "#B07D48", 5)
    s.line("chevron charpente", 526, 244, 360, 96, "#B07D48", 5)
    for i in range(1, 8):
        for signe in (1, -1):
            x = 360 - signe * (166 - i * 20)
            y = round(244 - i * 20 * 148 / 166)
            s.rect("liteau charpente", x - 4, y - 11, 8, 8, "#8A5A2B")
    for i in range(8):
        for signe in (1, -1):
            x1, y1 = 360 - signe * (172 - i * 21), 232 - i * 19
            s.line("tuile", x1, y1, x1 + signe * 24, y1 - 17, "#B45309", 5)
    s.circ("faitage", 360, 76, 8, "#B45309")
    s.circ("egout", 192, 232, 5, "#FFFFFF", INK, 2)
    s.path("gouttiere", "M176,246 q10,18 22,0", "#374151", 4)
    s.line("descente_p", 184, 254, 184, 344, "#6B7280", 7)
    s += P([(562, 268), (702, 268), (702, 346), (642, 346), (642, 308), (562, 308)], "#F4D6BC")
    s += L(562, 288, 672, 288, INK, 1.4) + L(672, 288, 672, 346, INK, 1.4)
    s.line("noue", 642, 308, 672, 288, LOAD, 3)
    s.line("aretier", 702, 268, 672, 288, REBAR, 3)
    s.colonne("g", [("charpente", "Charpente", "Roof structure", None),
                    ("tuile", "Tuile", "Roof tile", (250, 178)),
                    ("liteau", "Liteau", "Tile batten", (253, 185)),
                    ("chevron", "Chevron", "Common rafter", (224, 217)),
                    ("egout", "Égout du toit", "Eaves", (192, 232)),
                    ("gouttiere", "Gouttière", "Gutter", (180, 250)),
                    ("descente_p", "Descente pluviale", "Downpipe", (184, 318))], y0=26, pas=48)
    s.tag("faitage", 360, 30, "Faîtage", "Ridge", (360, 74), "middle")
    s.tag("arbaletrier", 706, 40, "Arbalétrier", "Principal rafter", (424, 177), "end")
    s.tag("panne", 706, 92, "Panne", "Purlin", (466, 200), "end")
    s.tag("poincon", 706, 144, "Poinçon", "King post", (360, 168), "end")
    s.tag("contrefiche", 706, 196, "Contrefiche", "Roof strut", (412, 197), "end")
    s.tag("aretier", 706, 238, "Arêtier", "Roof hip", (690, 276), "end")
    s.tag("noue", 548, 328, "Noue", "Roof valley", (654, 300), "end")
    s.tag("entrait", 290, 302, "Entrait", "Tie beam", (290, 252), "middle")
    s.tag("ferme", 416, 302, "Ferme", "Roof truss", None, "middle")


@scene(BAT, """
chape|Chape|Screed|Couche de mortier étalée sur une dalle pour la mettre à niveau avant le revêtement.|A mortar layer spread on a slab to level it before the finish.
colle|Mortier-colle|Tile adhesive|Colle à base de ciment qui fixe les carreaux sur leur support.|A cement based adhesive that fixes tiles to their base.
carrelage|Carrelage|Tiling|Revêtement de sol ou de mur fait de carreaux.|A floor or wall finish made of tiles.
plinthe|Plinthe|Skirting|Bande au pied d'un mur qui le protège et cache le joint avec le sol.|A strip at the foot of a wall that protects it and covers the floor joint.
flottante|Chape flottante|Floating screed|Chape posée sur un isolant, sans contact rigide avec la structure, contre les bruits de choc.|A screed laid on insulation, without rigid contact with the structure, to cut impact noise.
acoustique|Isolant acoustique|Sound insulation|Matériau souple qui amortit la transmission des bruits.|A soft material that damps the passage of noise.
faux|Faux plafond|Suspended ceiling|Plafond léger suspendu sous la dalle, qui cache les réseaux.|A light ceiling hung below the slab that hides services.
tremie|Trémie|Floor opening|Ouverture laissée dans un plancher pour un escalier, un ascenseur ou des gaines.|An opening left in a floor for a stair, a lift or ducts.
reservation|Réservation|Formed void|Vide prévu dans le béton au coulage pour faire passer un réseau ou sceller une pièce.|A void formed in concrete during casting for services or fixings.
fourreau|Fourreau|Sleeve|Tube qui protège un câble ou un tuyau à la traversée d'un mur ou d'une dalle.|A tube protecting a cable or pipe where it passes through a wall or slab.
gaine_t|Gaine technique|Service shaft|Conduit vertical qui regroupe les canalisations et les câbles d'un bâtiment.|A vertical shaft grouping the pipes and cables of a building.
""")
def plancher_fini(s):
    s += R(180, 70, 22, 166, BRICK)
    s += R(202, 200, 232, 36, CONC) + R(498, 200, 22, 36, CONC)
    s.rect("tremie", 436, 200, 60, 36, PAPER, MUTED, 1.2, 0, 'stroke-dasharray="5 4"')
    s.rect("reservation", 374, 200, 24, 36, PAPER)
    s.rect("acoustique", 202, 188, 232, 12, "#F4B6C2")
    s.rect("chape flottante", 202, 166, 232, 22, "#CBC6BA")
    s.rect("colle", 202, 160, 232, 6, "#6B7280")
    for x in range(202, 430, 39):
        s.rect("carrelage", x, 150, 37, 10, "#E7D3B1")
    s.rect("plinthe", 202, 122, 9, 28, "#E7D3B1")
    s.line("fourreau", 254, 196, 254, 246, "#6B7280", 13)
    s += L(254, 176, 254, 266, REBAR, 3)
    for x in (230, 300, 360, 420):
        s += L(x, 236, x, 284, MUTED, 1.4)
    s.rect("faux", 202, 284, 232, 13, "#FFFFFF")
    s.rect("gaine_t", 522, 60, 40, 280, "#FFFFFF")
    for x, c in ((532, LOAD), (542, "#8A5A2B"), (552, REBAR)):
        s.line("gaine_t", x, 60, x, 340, c, 3)
    s.colonne("g", [("plinthe", "Plinthe", "Skirting", (205, 126)),
                    ("carrelage", "Carrelage", "Tiling", (220, 155)),
                    ("colle", "Mortier-colle", "Tile adhesive", (214, 163)),
                    ("chape", "Chape", "Screed", (222, 178)),
                    ("fourreau", "Fourreau", "Sleeve", (252, 240)),
                    ("faux", "Faux plafond", "Suspended ceiling", (212, 292))], y0=38, pas=55)
    s.tag("reservation", 360, 46, "Réservation", "Formed void", (386, 212), "middle")
    s.tag("tremie", 466, 104, "Trémie", "Floor opening", (466, 214), "middle")
    s.tag("gaine_t", 706, 60, "Gaine technique", "Service shaft", (560, 100), "end")
    s.tag("flottante", 706, 160, "Chape flottante", "Floating screed", (424, 176), "end")
    s.tag("acoustique", 706, 262, "Isolant acoustique", "Sound insulation", (420, 195), "end")
