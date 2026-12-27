"""Fondations et soutènements."""
from dessin import *

FOND = "Fondations"


@scene(FOND, """
semelle|Semelle isolée|Pad footing|Fondation superficielle en béton armé placée sous un seul poteau pour répartir sa charge sur le sol.|A shallow reinforced concrete foundation under a single column that spreads its load over the ground.
proprete|Béton de propreté|Blinding concrete|Mince couche de béton peu dosé coulée au fond de la fouille pour avoir une surface propre avant de poser les aciers.|A thin layer of lean concrete at the bottom of the excavation that gives a clean surface for fixing steel.
amorce|Amorce de poteau|Stub column|Tronçon de poteau coulé entre la semelle et le niveau du plancher bas.|The length of column cast between the footing and the ground floor level.
attentes|Aciers en attente|Starter bars|Barres qui dépassent d'un ouvrage pour assurer la liaison avec la partie coulée ensuite.|Bars left projecting from a pour to connect it with the part cast later.
longrine|Longrine|Ground beam|Poutre en béton armé au niveau du sol qui relie les fondations ou porte les murs.|A reinforced concrete beam at ground level that ties footings together or carries walls.
remblai|Remblai|Fill|Terre ou matériau mis en place et compacté pour combler une fouille ou relever le terrain.|Soil or material placed and compacted to fill an excavation or raise the ground.
dallage|Dallage sur terre-plein|Ground bearing slab|Dalle en béton coulée directement sur un sol préparé, au rez-de-chaussée.|A concrete slab cast directly on prepared ground at ground floor level.
herisson|Hérisson|Hardcore layer|Lit de grosses pierres placé sous un dallage pour le stabiliser et couper les remontées d'eau.|A bed of coarse stone under a ground slab that stabilises it and stops water rising.
polyane|Film polyane|Polythene membrane|Film plastique posé sous le dallage pour empêcher l'humidité du sol de monter dans le béton.|A plastic sheet laid under the slab to stop ground moisture rising into the concrete.
fond|Fond de fouille|Formation level|Surface du sol au bas d'une excavation, sur laquelle la fondation va reposer.|The ground surface at the bottom of an excavation on which the foundation will sit.
profondeur|Profondeur de fondation|Founding depth|Distance entre la surface du terrain et la base de la fondation. Elle doit atteindre un sol porteur et stable.|The depth from ground surface to the foundation base. It must reach firm, stable soil.
portance|Contrainte admissible du sol|Allowable bearing pressure|Pression maximale qu'un sol peut recevoir sans rupture ni tassement excessif.|The greatest pressure the soil can take without failure or excessive settlement.
""")
def semelle_coupe(s):
    s += R(214, 120, 292, 240, SOIL, "none", 0)
    s.rect("remblai", 262, 121, 196, 169, "#EADBB7", "#8A7348", 1.2)
    s.rect("proprete", 280, 290, 160, 12, "#B9B4A8")
    s.rect("semelle", 292, 240, 136, 50, CONC)
    s.rect("amorce", 340, 120, 40, 120, CONC)
    s.rect(None, 340, 30, 40, 90, CONC)
    s.rect("longrine", 380, 108, 88, 32, CONC)
    s.rect("dallage", 214, 92, 126, 14, CONC)
    s.rect("herisson", 214, 106, 126, 22, ROCK, "#8A7348", 1.2)
    s.line("polyane", 214, 107, 340, 107, LOAD, 3, "7 4")
    s += L(468, 120, 506, 120, INK, 2)
    for x in (349, 371):
        s.line("attentes", x, 44, x, 282, ARMA, 2.6)
    s += L(298, 282, 422, 282, ARMA, 2.6)
    s.line("fond", 262, 303, 458, 303, "#7C5E2A", 3)
    s.dim("profondeur", 488, 121, 488, 302, "D", -12, 5)
    for x in (305, 345, 385, 415):
        s.arrow("portance", x, 342, x, 308, "#7C5E2A", 2.4, 9)
    s.colonne("g", [("dallage", "Dallage sur terre-plein", "Ground bearing slab", (232, 96)),
                    ("polyane", "Film polyane", "Polythene membrane", (268, 107)),
                    ("herisson", "Hérisson", "Hardcore layer", (300, 120)),
                    ("remblai", "Remblai", "Fill", (280, 190)),
                    ("proprete", "Béton de propreté", "Blinding concrete", (284, 296)),
                    ("fond", "Fond de fouille", "Formation level", (268, 303))])
    s.colonne("d", [("attentes", "Aciers en attente", "Starter bars", (372, 50)),
                    ("longrine", "Longrine", "Ground beam", (440, 124)),
                    ("amorce", "Amorce de poteau", "Stub column", (378, 185)),
                    ("profondeur", "Profondeur de fondation", "Founding depth", (488, 215)),
                    ("semelle", "Semelle isolée", "Pad footing", (424, 265)),
                    ("portance", "Contrainte admissible du sol", "Allowable bearing pressure", (416, 328))])


@scene(FOND, """
filante|Semelle filante|Strip footing|Fondation continue placée sous un mur ou sous une file de poteaux rapprochés.|A continuous footing under a wall or under a line of closely spaced columns.
jumelee|Semelle jumelée|Combined footing|Semelle unique qui reçoit deux poteaux proches, quand leurs semelles se chevaucheraient.|A single footing carrying two close columns whose separate footings would overlap.
excentree|Semelle excentrée|Eccentric footing|Semelle dont le poteau n'est pas au centre, souvent parce qu'elle touche la limite de propriété.|A footing with an off centre column, often because it touches the property boundary.
limite|Limite de propriété|Property line|Ligne qui sépare juridiquement deux terrains. Une fondation ne doit pas la dépasser.|The legal line between two plots. A foundation must not cross it.
redress|Longrine de redressement|Strap beam|Poutre rigide qui relie une semelle excentrée à une semelle voisine pour reprendre le moment dû à l'excentrement.|A stiff beam linking an eccentric footing to a neighbouring one to resist the eccentricity moment.
radier|Radier général|Raft foundation|Grande dalle de fondation qui couvre toute l'emprise du bâtiment et répartit les charges des poteaux et des voiles.|A large slab under the whole building that spreads the loads of all columns and walls.
puits|Puits de fondation|Pier foundation|Fondation semi-profonde creusée puis remplie de béton pour atteindre un bon sol situé à quelques mètres.|A semi deep foundation, dug then filled with concrete, reaching firm soil a few metres down.
""")
def types_fondations(s):
    s.separations(3, 2)
    s.rect(None, 40, 32, 160, 68, BRICK)
    s.rect("filante", 22, 100, 196, 24, CONC)
    s.tag("filante", 120, 148, "Semelle filante", "Strip footing", None, "middle")
    for x in (298, 392):
        s.rect(None, x, 32, 30, 68, CONC)
    s.rect("jumelee", 270, 100, 180, 24, CONC)
    s.tag("jumelee", 360, 148, "Semelle jumelée", "Combined footing", None, "middle")
    s.line("limite", 690, 14, 690, 130, REBAR, 2.4, "10 4 2 4")
    s.rect(None, 658, 32, 30, 68, CONC)
    s.rect("excentree", 588, 100, 100, 24, CONC)
    s.tag("excentree", 600, 148, "Semelle excentrée", "Eccentric footing", None, "middle")
    s.tag("limite", 648, 44, "Limite de propriété", "Property line", (689, 70), "end")
    s.line("limite", 20, 194, 20, 304, REBAR, 2.4, "10 4 2 4")
    s.rect(None, 22, 202, 28, 72, CONC)
    s.rect(None, 176, 202, 28, 72, CONC)
    s.rect("redress", 50, 242, 126, 20, CONC)
    s.rect(None, 22, 274, 66, 22, CONC)
    s.rect(None, 154, 274, 72, 22, CONC)
    s.tag("redress", 120, 328, "Longrine de redressement", "Strap beam", None, "middle")
    for x in (262, 345, 428):
        s.rect(None, x, 202, 28, 68, CONC)
    s.rect("radier", 250, 270, 220, 26, CONC)
    s.tag("radier", 360, 328, "Radier général", "Raft foundation", None, "middle")
    s += R(492, 234, 216, 62, SOIL, "none", 0) + R(492, 290, 216, 14, ROCK, "none", 0) + L(492, 234, 708, 234, INK, 2)
    s.rect(None, 586, 194, 28, 44, CONC)
    s.rect("puits", 574, 238, 52, 54, CONC)
    s.tag("puits", 600, 328, "Puits de fondation", "Pier foundation", None, "middle")


@scene(FOND, """
profonde|Fondation profonde|Deep foundation|Fondation qui va chercher un sol résistant loin sous la surface, généralement avec des pieux.|A foundation that reaches strong ground far below the surface, usually with piles.
tete|Semelle sur pieux|Pile cap|Massif en béton armé qui coiffe un ou plusieurs pieux et leur transmet la charge du poteau.|A reinforced concrete block on top of one or more piles that passes them the column load.
recepage|Recépage|Pile head trimming|Démolition du béton de mauvaise qualité en tête d'un pieu pour le raccorder à la semelle.|Breaking off the poor concrete at a pile head before joining it to the cap.
flottant|Pieu flottant|Friction pile|Pieu qui transmet la charge surtout par frottement sur sa surface latérale.|A pile that transfers load mainly by friction along its shaft.
pointe|Pieu résistant en pointe|End bearing pile|Pieu qui s'appuie par sa base sur une couche très résistante.|A pile resting with its base on a very strong layer.
micro|Micropieu|Micropile|Pieu de petit diamètre, souvent moins de 25 cm, utile en accès difficile ou pour renforcer une fondation.|A small diameter pile, often under 25 cm, used where access is tight or to strengthen foundations.
lateral|Frottement latéral|Skin friction|Résistance au glissement entre la surface du pieu et le sol qui l'entoure.|The resistance to sliding between the pile shaft and the surrounding soil.
resist|Résistance de pointe|End bearing|Part de la charge reprise par le sol situé sous la base du pieu.|The part of the load carried by the soil under the pile base.
negatif|Frottement négatif|Negative skin friction|Effort vers le bas qu'un sol qui tasse exerce sur le pieu et qui s'ajoute à la charge.|A downward drag that settling soil applies to a pile, adding to its load.
compressible|Couche compressible|Compressible layer|Couche de sol, comme une argile molle ou une vase, qui se tasse beaucoup sous la charge.|A soil layer such as soft clay or mud that settles a lot under load.
substratum|Substratum|Bedrock|Couche rocheuse ou très résistante située sous les terrains meubles.|The rock or very strong layer lying below loose soils.
""")
def pieux(s):
    s.rect("compressible", 232, 96, 256, 100, "#DCCFB4", "none", 0)
    s += R(232, 196, 256, 92, SOIL, "none", 0) + L(232, 96, 488, 96, INK, 2)
    s.rect("substratum", 232, 288, 256, 70, ROCK, "#8A7348", 1.2)
    s.rect(None, 318, 22, 34, 42, CONC)
    s.rect("tete", 270, 64, 130, 32, CONC)
    s.rect("flottant profonde", 284, 96, 26, 164, CONC)
    s.rect("pointe profonde", 360, 96, 26, 216, CONC)
    for x in (284, 360):
        s.rect("recepage", x, 84, 26, 12, "#C7B299")
    s.rect(None, 436, 80, 34, 16, CONC)
    s.line("micro profonde", 453, 96, 453, 322, "#5B6675", 7)
    for x in (353, 393):
        s.arrow("lateral", x, 244, x, 208, GREEN, 2.6, 9)
        s.arrow("lateral", x, 286, x, 252, GREEN, 2.6, 9)
    for x in (277, 318):
        s.arrow("negatif", x, 112, x, 160, REBAR, 2.6, 9)
    for x in (363, 383):
        s.arrow("resist", x, 346, x, 316, LOAD, 3, 10)
    s.colonne("g", [("tete", "Semelle sur pieux", "Pile cap", (272, 74)),
                    ("recepage", "Recépage", "Pile head trimming", (286, 90)),
                    ("compressible", "Couche compressible", "Compressible layer", (242, 150)),
                    ("negatif", "Frottement négatif", "Negative skin friction", (277, 156)),
                    ("flottant", "Pieu flottant", "Friction pile", (290, 236)),
                    ("substratum", "Substratum", "Bedrock", (252, 318))])
    s.colonne("d", [("profonde", "Fondation profonde", "Deep foundation", (386, 108)),
                    ("micro", "Micropieu", "Micropile", (453, 168)),
                    ("lateral", "Frottement latéral", "Skin friction", (393, 226)),
                    ("pointe", "Pieu résistant en pointe", "End bearing pile", (386, 298)),
                    ("resist", "Résistance de pointe", "End bearing", (384, 338))], pas=72)


@scene(FOND, """
fore|Pieu foré|Bored pile|Pieu réalisé en creusant d'abord un trou dans le sol, puis en le remplissant de béton armé.|A pile made by drilling a hole first and then filling it with reinforced concrete.
tariere|Tarière|Auger|Outil en forme de vis qui fore le sol et remonte les déblais.|A screw shaped tool that drills the ground and brings up the spoil.
boue|Boue bentonitique|Bentonite slurry|Mélange d'eau et d'argile bentonite qui remplit un forage pour empêcher ses parois de s'effondrer.|A mix of water and bentonite clay that fills a bore to stop its sides collapsing.
cage|Cage d'armature|Reinforcement cage|Ensemble d'aciers assemblés à l'avance puis descendus dans le forage ou posés dans le coffrage.|Steel bars tied together in advance, then lowered into the bore or set in the formwork.
plongeur|Tube plongeur|Tremie pipe|Tube qui amène le béton au fond du forage pour le remplir de bas en haut sans le mélanger à la boue.|A pipe that delivers concrete to the bottom of the bore so it fills upwards without mixing with slurry.
battu|Pieu battu|Driven pile|Pieu préfabriqué ou métallique enfoncé dans le sol à coups répétés.|A precast or steel pile forced into the ground by repeated blows.
mouton|Mouton de battage|Pile hammer|Lourde masse qui tombe sur la tête du pieu pour l'enfoncer.|A heavy mass dropped on the pile head to drive it in.
""")
def execution_pieux(s):
    s += R(0, 112, 720, 184, SOIL, "none", 0) + L(0, 112, 720, 112, INK, 2)
    s.rect("fore", 70, 112, 40, 168, PAPER)
    s.rect("boue fore", 250, 112, 40, 168, "#BFDCCB")
    s.rect("fore", 430, 112, 40, 168, "#BFDCCB")
    s.rect(None, 430, 214, 40, 66, CONC)
    s.rect(None, 74, 58, 32, 20, ASPHALT)
    s.line("tariere", 90, 78, 90, 270, "#4B5563", 6)
    for y in range(128, 264, 24):
        s.path("tariere", f"M74,{y} Q90,{y + 22} 106,{y + 10}", "#4B5563", 4)
    for x in (256, 270, 284):
        s.line("cage", x, 58, x, 252, ARMA, 2.6)
    for y in range(70, 260, 30):
        s.line("cage", 254, y, 286, y, ARMA, 2)
    s.poly("plongeur", [(432, 52), (468, 52), (455, 74), (445, 74)], "#C9CED6")
    s.line("plongeur", 450, 72, 450, 248, "#374151", 9)
    s += L(592, 30, 592, 112, "#6B7280", 3) + L(668, 30, 668, 112, "#6B7280", 3)
    s.rect("mouton", 608, 56, 44, 34, "#374151")
    s += arrow(664, 56, 664, 100, REBAR, 3, 11)
    s.poly("battu", [(618, 100), (642, 100), (642, 252), (630, 274), (618, 252)], CONC)
    s.tag("fore", 90, 24, "Pieu foré", "Bored pile", (90, 118), "middle")
    s.tag("cage", 270, 24, "Cage d'armature", "Reinforcement cage", None, "middle")
    s.tag("mouton", 630, 22, "Mouton de battage", "Pile hammer", None, "middle")
    s.tag("tariere", 90, 326, "Tarière", "Auger", (92, 262), "middle")
    s.tag("boue", 270, 326, "Boue bentonitique", "Bentonite slurry", (262, 268), "middle")
    s.tag("plongeur", 450, 326, "Tube plongeur", "Tremie pipe", (450, 240), "middle")
    s.tag("battu", 630, 326, "Pieu battu", "Driven pile", (630, 264), "middle")


@scene(FOND, """
moulee|Paroi moulée|Diaphragm wall|Mur en béton armé coulé dans une tranchée profonde avant de terrasser, souvent sous boue bentonitique.|A reinforced concrete wall cast in a deep trench before excavation, often under bentonite slurry.
tirant|Tirant d'ancrage|Ground anchor|Armature tendue, scellée loin dans le terrain, qui retient un mur ou une paroi.|A tensioned tendon grouted deep in the ground that holds back a wall.
bulbe|Bulbe de scellement|Grout bulb|Partie terminale d'un tirant, noyée dans un coulis, qui l'accroche au terrain.|The grouted end of an anchor that grips the surrounding ground.
palp|Rideau de palplanches|Sheet pile wall|Profilés métalliques emboîtés et enfoncés côte à côte pour retenir la terre ou l'eau.|Interlocking steel sections driven side by side to hold back soil or water.
buton|Buton|Strut|Pièce comprimée placée en travers d'une fouille pour empêcher les parois de se rapprocher.|A compression member placed across an excavation to stop the walls moving inwards.
fiche|Fiche d'un écran|Wall embedment|Partie d'une paroi ou d'une palplanche enfoncée sous le fond de fouille, qui assure sa stabilité.|The part of a wall below excavation level that keeps it stable.
nappe|Nappe phréatique|Water table|Eau qui remplit les vides du sol à partir d'une certaine profondeur.|The water that fills the voids of the ground below a certain depth.
rabat|Rabattement de nappe|Dewatering|Abaissement du niveau de l'eau souterraine par pompage pour travailler au sec.|Lowering the groundwater by pumping so that work can be done in the dry.
fouille|Fouille en pleine masse|Bulk excavation|Terrassement de toute la surface d'un ouvrage jusqu'au niveau voulu.|Excavating the whole area of a structure down to the required level.
""")
def fouille(s):
    s += R(0, 90, 720, 270, SOIL, "none", 0)
    s += R(240, 80, 240, 190, PAPER, "none", 0)
    s.rect("fouille", 252, 92, 222, 178, PAPER, "none", 0)
    s += L(0, 90, 228, 90, INK, 2) + L(484, 90, 720, 90, INK, 2) + L(252, 270, 476, 270, INK, 2)
    for x1, y1, x2, y2 in ((240, 140, 130, 196), (240, 200, 140, 252)):
        s.line("tirant", x1, y1, x2, y2, ARMA, 3)
        s.line("bulbe", x2, y2, x2 - 56, y2 + 28, "#6B7280", 12, None, "round")
    s.rect("moulee", 228, 78, 24, 254, CONC)
    s.rect("buton", 252, 108, 224, 12, STEEL)
    s.line("palp", 480, 78, 480, 322, "#374151", 9)
    s.dim("fiche", 502, 270, 502, 322, "f", 12, 5)
    s.line("nappe", 508, 222, 720, 222, LOAD, 2.4, "9 4")
    s += P([(640, 210), (654, 210), (647, 221)], PAPER, LOAD)
    s.rect("rabat", 448, 270, 14, 66, "#D6E4F2", LOAD)
    s.rect("rabat", 443, 254, 24, 16, "#6B7280")
    s.path("rabat", "M254,296 Q400,300 448,330", LOAD, 2.2, "none", "7 4")
    s.tag("moulee", 14, 32, "Paroi moulée", "Diaphragm wall", (230, 96))
    s.tag("tirant", 14, 106, "Tirant d'ancrage", "Ground anchor", (188, 166))
    s.tag("bulbe", 14, 318, "Bulbe de scellement", "Grout bulb", (100, 270))
    s.tag("buton", 360, 34, "Buton", "Strut", (360, 110), "middle")
    s.tag("palp", 706, 32, "Rideau de palplanches", "Sheet pile wall", (483, 98), "end")
    s.tag("nappe", 706, 168, "Nappe phréatique", "Water table", (600, 222), "end")
    s.tag("fiche", 706, 322, "Fiche d'un écran", "Wall embedment", (502, 300), "end")
    s.tag("fouille", 360, 190, "Fouille en pleine masse", "Bulk excavation", None, "middle")
    s.tag("rabat", 330, 328, "Rabattement de nappe", "Dewatering", (447, 312), "middle")


@scene(FOND, """
soutenement|Mur de soutènement|Retaining wall|Ouvrage qui retient des terres quand le terrain change brusquement de niveau.|A structure that holds back soil where ground level changes sharply.
poids|Mur poids|Gravity wall|Mur massif qui résiste à la poussée des terres grâce à son propre poids.|A massive wall that resists earth pressure through its own weight.
gabion|Mur en gabions|Gabion wall|Mur fait de cages en grillage remplies de pierres. Il est souple et laisse passer l'eau.|A wall of wire baskets filled with stones. It is flexible and lets water through.
armee|Terre armée|Reinforced earth|Remblai renforcé par des bandes métalliques ou synthétiques accrochées à des écailles de parement.|Backfill reinforced with metal or synthetic strips fixed to facing panels.
cloue|Paroi clouée|Soil nailed wall|Talus raidi renforcé par des barres scellées dans le sol, avec un parement en béton projeté.|A steep face reinforced by bars grouted into the soil and faced with sprayed concrete.
projete|Béton projeté|Shotcrete|Béton envoyé à grande vitesse sur une surface à l'aide d'une lance, sans coffrage.|Concrete sprayed at high speed onto a surface with a nozzle, without formwork.
berlinoise|Paroi berlinoise|Soldier pile wall|Soutènement fait de profilés verticaux entre lesquels on glisse des planches ou du béton à mesure que l'on terrasse.|Vertical steel sections with boards or concrete placed between them as excavation proceeds.
""")
def soutenement(s):
    s.separations(3, 2)
    s += P([(120, 38), (226, 38), (226, 122), (120, 122)], SOIL, "none", 0)
    s.poly("soutenement", [(104, 30), (122, 30), (122, 100), (156, 100), (156, 122), (78, 122), (78, 100), (104, 100)], CONC)
    s.tag("soutenement", 120, 148, "Mur de soutènement", "Retaining wall", None, "middle")
    s += R(378, 38, 88, 84, SOIL, "none", 0)
    s.poly("poids soutenement", [(350, 30), (380, 30), (380, 122), (292, 122)], CONC)
    s.tag("poids", 360, 148, "Mur poids", "Gravity wall", None, "middle")
    s += R(618, 38, 88, 84, SOIL, "none", 0)
    for i, x0 in enumerate((520, 544, 568)):
        y = 92 - 31 * i
        for x in range(x0, 618, 40):
            larg = min(40, 618 - x)
            s.rect("gabion soutenement", x, y, larg, 30, "#FFFFFF")
            for dx in range(8, larg - 4, 12):
                s += CIRC(x + dx, y + 10, 5.5, "#B8B2A6") + CIRC(x + dx + 3, y + 22, 5.5, "#C9C3B7")
    s.tag("gabion", 600, 148, "Mur en gabions", "Gabion wall", None, "middle")
    s += R(72, 200, 150, 96, SOIL, "none", 0)
    for y in (214, 236, 258, 280):
        s.line("armee soutenement", 72, y, 204, y, "#4B5563", 3, "10 3")
    for y in (200, 232, 264):
        s.rect("armee soutenement", 58, y, 14, 32, "#D8D3C8")
    s.tag("armee", 120, 328, "Terre armée", "Reinforced earth", None, "middle")
    s += P([(318, 222), (464, 222), (464, 296), (290, 296)], SOIL, "none", 0)
    for y in (236, 256, 276):
        x = 318 - (y - 222) * 0.38
        s.line("cloue soutenement", round(x), y, round(x) + 110, y + 14, ARMA, 3)
        s.circ("cloue soutenement", round(x), y, 4, ARMA)
    s.line("projete cloue", 317, 222, 289, 296, "#7D776B", 9)
    s.tag("projete", 396, 196, "Béton projeté", "Shotcrete", (308, 244), "middle")
    s.tag("cloue", 360, 328, "Paroi clouée", "Soil nailed wall", None, "middle")
    for x in (520, 600, 680):
        s.rect("berlinoise soutenement", x - 8, 196, 16, 108, STEEL)
    for y in (208, 230, 252, 274):
        for x in (528, 608):
            s.rect("berlinoise soutenement", x, y, 64, 20, WOOD)
    s.tag("berlinoise", 600, 328, "Paroi berlinoise", "Soldier pile wall", None, "middle")


@scene(FOND, """
voile|Voile d'un mur de soutènement|Wall stem|Partie verticale du mur qui retient directement les terres.|The vertical part of the wall that directly holds back the soil.
patin|Patin|Toe|Partie de la semelle d'un mur située du côté opposé aux terres retenues.|The part of the wall footing on the side away from the retained soil.
talon|Talon|Heel|Partie de la semelle située sous les terres retenues, dont le poids aide à la stabilité.|The part of the footing under the retained soil, whose weight helps stability.
beche|Bêche|Shear key|Redan sous la semelle qui augmente la résistance au glissement.|A downward rib under the footing that increases resistance to sliding.
barbacane|Barbacane|Weep hole|Petit trou traversant un mur pour évacuer l'eau retenue derrière lui.|A small hole through a wall that lets trapped water escape.
drain|Drain|Drain pipe|Tuyau percé, entouré de gravier, qui recueille et évacue l'eau du sol.|A perforated pipe wrapped in gravel that collects and removes ground water.
poussee|Poussée des terres|Active earth pressure|Force horizontale que le sol retenu exerce sur un mur.|The horizontal force that retained soil exerts on a wall.
butee|Butée des terres|Passive earth pressure|Résistance du sol situé devant un ouvrage qui s'oppose à son déplacement.|The resistance of the soil in front of a structure against its movement.
renv|Renversement|Overturning|Basculement d'un mur autour de son arête avant sous l'effet de la poussée.|Rotation of a wall about its front edge under earth pressure.
glis|Glissement de la base|Base sliding|Déplacement horizontal d'un mur quand le frottement sous la semelle est insuffisant.|Horizontal movement of a wall when friction under the base is too low.
surcharge|Surcharge|Surcharge load|Charge posée sur le terrain derrière un mur, par exemple une route, qui augmente la poussée.|A load on the ground behind a wall, such as a road, that increases the pressure.
""")
def mur_cantilever(s):
    s += R(356, 80, 150, 200, SOIL, "none", 0) + L(356, 80, 506, 80, INK, 2)
    s += R(214, 244, 116, 40, SOIL, "none", 0) + L(214, 244, 330, 244, INK, 2)
    s.rect("voile", 330, 80, 26, 200, CONC)
    s.rect("patin", 270, 280, 60, 28, CONC)
    s.rect(None, 330, 280, 26, 28, CONC)
    s.rect("talon", 356, 280, 114, 28, CONC)
    s.rect("beche", 420, 308, 24, 24, CONC)
    s.line("surcharge", 364, 46, 498, 46, LOAD, 2.4)
    for x in range(368, 500, 26):
        s.arrow("surcharge", x, 46, x, 78, LOAD, 2, 8)
    for i, y in enumerate((120, 160, 200, 240)):
        s.arrow("poussee", 400 + 24 * i, y, 359, y, REBAR, 2.6, 10)
    s.arrow("butee", 240, 262, 327, 262, GREEN, 2.8, 10)
    s.line("barbacane", 322, 232, 362, 236, LOAD, 6)
    s.circ("drain", 370, 268, 9, "#FFFFFF")
    s.path("renv", "M320,70 Q250,70 232,140", REBAR, 3)
    s.arrow("renv", 236, 128, 230, 150, REBAR, 3, 11)
    s.arrow("glis", 420, 346, 296, 346, REBAR, 3.2, 12)
    s.colonne("g", [("renv", "Renversement", "Overturning", (262, 88)),
                    ("voile", "Voile d'un mur de soutènement", "Wall stem", (334, 150)),
                    ("barbacane", "Barbacane", "Weep hole", (326, 233)),
                    ("butee", "Butée des terres", "Passive earth pressure", (270, 262)),
                    ("patin", "Patin", "Toe", (282, 296)),
                    ("glis", "Glissement de la base", "Base sliding", (310, 346))])
    s.colonne("d", [("surcharge", "Surcharge", "Surcharge load", (490, 46)),
                    ("poussee", "Poussée des terres", "Active earth pressure", (430, 180)),
                    ("drain", "Drain", "Drain pipe", (378, 266)),
                    ("talon", "Talon", "Heel", (462, 296)),
                    ("beche", "Bêche", "Shear key", (442, 322))], y0=30, pas=72)
