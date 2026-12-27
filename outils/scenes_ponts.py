"""Ponts : éléments, types, câbles, construction."""
from dessin import *

PONT = "Ponts"


@scene(PONT, """
tablier|Tablier|Bridge deck|Partie du pont qui porte directement la circulation d'un appui à l'autre.|The part of a bridge that carries the traffic from one support to the next.
pile|Pile de pont|Bridge pier|Appui intermédiaire d'un pont, entre deux travées.|An intermediate support of a bridge between two spans.
culee|Culée|Abutment|Appui d'extrémité d'un pont, qui porte le tablier et retient le remblai d'accès.|The end support of a bridge that carries the deck and holds back the approach fill.
chevetre|Chevêtre|Pier cap|Poutre au sommet d'une pile ou d'une culée, qui reçoit les appareils d'appui.|The beam on top of a pier or abutment that receives the bearings.
appareil|Appareil d'appui|Bridge bearing|Pièce, souvent en élastomère fretté, entre le tablier et son appui pour permettre de petits mouvements.|A pad, often laminated rubber, between deck and support that allows small movements.
joint_ch|Joint de chaussée|Road expansion joint|Dispositif en bout de tablier qui assure la continuité du roulement malgré la dilatation.|A device at the deck end that keeps the road continuous while the bridge expands.
transition|Dalle de transition|Approach slab|Dalle entre le pont et le remblai qui évite la formation d'une marche quand le remblai tasse.|A slab between bridge and fill that prevents a step forming when the fill settles.
affouille|Affouillement|Scour|Creusement du sol autour d'une fondation par le courant, dangereux pour les ponts.|The washing away of ground around a foundation by flowing water, a danger for bridges.
tirant_air|Tirant d'air|Headroom under bridge|Hauteur libre sous un pont, entre l'eau ou la chaussée et le dessous du tablier.|The clear height under a bridge, from water or road to the deck underside.
travee_c|Travée centrale|Main span|Travée du milieu d'un pont, souvent la plus longue, qui franchit l'obstacle.|The middle span of a bridge, often the longest, which crosses the obstacle.
""")
def elements_pont(s):
    s += P([(0, 150), (90, 150), (200, 300), (520, 300), (630, 150), (720, 150), (720, 360), (0, 360)], SOIL)
    s += P([(155, 238), (565, 238), (520, 300), (200, 300)], WATER, "none", 0)
    s.rect("tablier", 80, 104, 560, 22, CONC)
    s += L(80, 100, 640, 100, "#374151", 3)
    for x in (84, 604):
        s.rect("culee", x, 140, 32, 62, CONC)
        s.rect("culee", x - 8, 202, 48, 14, CONC)
    for x in (260, 436):
        s.rect("pile", x + 4, 144, 20, 148, CONC)
        s.rect(None, x - 10, 292, 48, 16, CONC)
        s.rect("chevetre", x - 14, 130, 56, 14, CONC)
    for x in (90, 250, 278, 426, 454, 614):
        s.rect("appareil", x, 126, 14, 6 if x in (90, 614) else 4, "#374151")
    for x in (90, 614):
        s.rect("appareil", x, 132, 14, 8, "#374151")
    s.line("joint_ch", 80, 94, 80, 128, REBAR, 4)
    s.line("joint_ch", 640, 94, 640, 128, REBAR, 4)
    s.poly("transition", [(640, 108), (700, 124), (700, 134), (640, 118)], CONC)
    s.path("affouille", "M236,300 q14,26 34,26 t34,-26", "#7C5E2A", 2.4, "#A9D3EE")
    s.dim("tirant_air", 370, 128, 370, 236, "", 0, 0)
    s.dim("travee_c", 272, 72, 448, 72, "", 0, 0)
    s.tag("tablier", 256, 30, "Tablier", "Bridge deck", (206, 108), "middle")
    s.tag("travee_c", 360, 30, "Travée centrale", "Main span", (360, 72), "middle")
    s.tag("joint_ch", 14, 40, "Joint de chaussée", "Road expansion joint", (80, 96))
    s.tag("culee", 14, 250, "Culée", "Abutment", (90, 196))
    s.tag("appareil", 14, 320, "Appareil d'appui", "Bridge bearing", (94, 136))
    s.tag("chevetre", 490, 30, "Chevêtre", "Pier cap", (468, 134), "middle")
    s.tag("transition", 706, 54, "Dalle de transition", "Approach slab", (672, 122), "end")
    s.tag("tirant_air", 360, 180, "Tirant d'air", "Headroom", None, "start")
    s.tag("pile", 706, 250, "Pile de pont", "Bridge pier", (460, 214), "end")
    s.tag("affouille", 360, 338, "Affouillement", "Scour", (292, 312), "middle")


@scene(PONT, """
poutres|Pont à poutres|Girder bridge|Pont dont le tablier repose sur des poutres, la solution la plus courante pour les portées moyennes.|A bridge whose deck rests on girders, the usual choice for medium spans.
pont_dalle|Pont-dalle|Slab bridge|Pont dont le tablier est une dalle en béton sans poutres, pour les petites portées.|A bridge whose deck is a concrete slab without girders, for short spans.
arc_p|Pont en arc|Arch bridge|Pont porté par un arc qui transmet les charges en compression vers ses extrémités.|A bridge carried by an arch that takes loads in compression to its ends.
suspendu|Pont suspendu|Suspension bridge|Pont dont le tablier est accroché à de grands câbles porteurs, pour les très grandes portées.|A bridge whose deck hangs from large main cables, for very long spans.
haubans|Pont à haubans|Cable stayed bridge|Pont dont le tablier est soutenu par des câbles inclinés reliés directement aux pylônes.|A bridge whose deck is held by inclined cables running straight to the pylons.
passerelle|Passerelle|Footbridge|Pont léger réservé aux piétons et parfois aux vélos.|A light bridge for pedestrians and sometimes cyclists.
viaduc|Viaduc|Viaduct|Long pont à nombreuses travées qui franchit une vallée ou une ville.|A long bridge with many spans crossing a valley or a town.
dalot|Dalot|Box culvert|Petit ouvrage rectangulaire en béton qui fait passer l'eau sous une route.|A small concrete box that carries water under a road.
buse|Buse|Pipe culvert|Conduit circulaire placé sous une route pour laisser passer l'eau.|A round pipe under a road that lets water through.
""")
def types_ponts(s):
    s.separations(3, 3)
    s.rect("poutres", 40, 28, 160, 9, CONC)
    s.rect("poutres", 40, 37, 160, 14, "#6B7280")
    for x in (48, 182):
        s.rect("poutres", x, 51, 12, 26, CONC)
    s.rect("pont_dalle", 290, 32, 140, 16, CONC)
    for x in (296, 414):
        s.rect("pont_dalle", x, 48, 12, 30, CONC)
    s.rect("arc_p", 520, 24, 160, 8, CONC)
    s.path("arc_p", "M524,78 Q600,0 676,78", "#6B7280", 6)
    for x in (548, 574, 626, 652):
        s.line("arc_p", x, 32, x, 52 if x in (574, 626) else 66, "#6B7280", 3)
    s.line("suspendu", 22, 182, 218, 182, INK, 5)
    s.path("suspendu", "M22,180 Q50,168 70,134 Q120,222 170,134 Q190,168 218,180", "#374151", 2.4)
    for x in (70, 170):
        s.line("suspendu", x, 132, x, 196, "#374151", 5)
    for x, y in ((90, 161), (105, 172), (120, 177), (135, 172), (150, 161)):
        s.line("suspendu", x, y, x, 182, "#374151", 1.2)
    s.line("haubans", 262, 182, 458, 182, INK, 5)
    s.line("haubans", 360, 128, 360, 196, "#374151", 6)
    for dx in (30, 58, 86):
        s.line("haubans", 360, 130 + dx // 5, 360 - dx, 182, "#374151", 1.6)
        s.line("haubans", 360, 130 + dx // 5, 360 + dx, 182, "#374151", 1.6)
    s.path("passerelle", "M524,196 Q600,166 676,196", "#8A5A2B", 7)
    s.path("passerelle", "M524,180 Q600,150 676,180", "#8A5A2B", 2)
    for x, y in ((540, 189), (570, 182), (600, 180), (630, 182), (660, 189)):
        s.line("passerelle", x, y, x, y - 16, "#8A5A2B", 1.6)
    s += CIRC(600, 154, 5, INK) + L(600, 159, 600, 172, INK, 3)
    s.rect("viaduc", 24, 264, 192, 10, CONC)
    for x in range(36, 210, 42):
        s.rect("viaduc", x - 5, 274, 10, 34, CONC)
    s += R(260, 262, 200, 46, SOIL, "none", 0) + R(260, 258, 200, 6, "#4B5563", "none", 0)
    s.rect("dalot", 322, 270, 76, 38, CONC)
    s.rect(None, 334, 280, 52, 22, "#A9D3EE")
    s += R(500, 262, 200, 46, SOIL, "none", 0) + R(500, 258, 200, 6, "#4B5563", "none", 0)
    s.circ("buse", 600, 288, 20, CONC, INK, 1.6)
    s.circ(None, 600, 288, 13, "#A9D3EE")
    for i, (k, fr, en) in enumerate((("poutres", "Pont à poutres", "Girder bridge"),
                                     ("pont_dalle", "Pont-dalle", "Slab bridge"),
                                     ("arc_p", "Pont en arc", "Arch bridge"),
                                     ("suspendu", "Pont suspendu", "Suspension bridge"),
                                     ("haubans", "Pont à haubans", "Cable stayed bridge"),
                                     ("passerelle", "Passerelle", "Footbridge"), ("viaduc", "Viaduc", "Viaduct"),
                                     ("dalot", "Dalot", "Box culvert"), ("buse", "Buse", "Pipe culvert"))):
        s.tag(k, 120 + 240 * (i % 3), 96 + 120 * (i // 3) + (1 if i < 6 else 0), fr, en, None, "middle")


@scene(PONT, """
pylone|Pylône|Pylon|Mât vertical qui porte les câbles d'un pont suspendu ou à haubans.|The tall mast carrying the cables of a suspension or cable stayed bridge.
porteur|Câble porteur|Main cable|Gros câble qui passe sur les pylônes et porte le tablier par les suspentes.|The large cable running over the pylons that carries the deck through hangers.
suspente|Suspente|Hanger cable|Câble vertical qui accroche le tablier au câble porteur.|A vertical cable hanging the deck from the main cable.
hauban|Hauban|Stay cable|Câble incliné tendu entre un pylône et le tablier.|An inclined cable stretched from a pylon to the deck.
massif|Massif d'ancrage|Anchorage block|Énorme bloc de béton qui retient les extrémités des câbles porteurs.|A huge concrete block holding the ends of the main cables.
selle|Selle de câble|Cable saddle|Pièce en haut d'un pylône sur laquelle repose le câble porteur.|The fitting on top of a pylon on which the main cable sits.
""")
def cables(s):
    s += R(0, 284, 720, 76, WATER, "none", 0)
    s.rect(None, 40, 226, 640, 10, CONC)
    s.path("porteur", "M46,222 Q130,190 200,70 Q290,330 380,70", "#374151", 4)
    for x, y in ((236, 153), (263, 188), (290, 200), (317, 188), (344, 153)):
        s.line("suspente", x, y, x, 226, "#374151", 2)
    for x in (200, 380):
        s.rect("pylone", x - 8, 70, 16, 232, CONC)
        s.circ("selle", x, 70, 9, STEEL)
    s.rect("massif", 24, 214, 46, 44, ROCK)
    s.rect("pylone", 560, 60, 18, 242, CONC)
    for dx, y in ((50, 100), (80, 90), (110, 80)):
        s.line("hauban", 569, y, 569 - dx, 226, "#374151", 2)
        s.line("hauban", 569, y, 569 + dx, 226, "#374151", 2)
    s.tag("selle", 110, 40, "Selle de câble", "Cable saddle", (196, 66), "middle")
    s.tag("porteur", 290, 40, "Câble porteur", "Main cable", (222, 126), "middle")
    s.tag("suspente", 300, 262, "Suspente", "Hanger cable", (293, 214), "middle")
    s.tag("massif", 14, 320, "Massif d'ancrage", "Anchorage block", (46, 252))
    s.tag("pylone", 462, 40, "Pylône", "Pylon", (384, 100), "middle")
    s.tag("hauban", 660, 30, "Hauban", "Stay cable", (622, 143), "middle")


@scene(PONT, """
encorbellement|Encorbellement successif|Balanced cantilever|Construction d'un tablier par tronçons ajoutés symétriquement de part et d'autre d'une pile.|Building a deck in segments added equally on both sides of a pier.
poussage|Poussage du tablier|Incremental launching|Tablier fabriqué derrière une culée puis poussé au-dessus des piles.|A deck built behind an abutment and then pushed out over the piers.
cintre|Cintre|Arch centring|Charpente provisoire qui soutient un arc ou une voûte pendant sa construction.|A temporary frame supporting an arch or vault while it is built.
voussoir|Voussoir|Deck segment|Tronçon préfabriqué ou coulé en place d'un tablier ou d'une voûte.|A precast or cast in place piece of a deck or vault.
clavage|Clavage|Closure pour|Bétonnage du dernier tronçon qui réunit les deux parties d'un tablier.|The last concrete pour that joins the two halves of a deck.
caisson|Poutre-caisson|Box girder|Poutre creuse en forme de boîte, très rigide en torsion.|A hollow box shaped beam, very stiff in torsion.
mixte|Pont mixte|Composite bridge|Pont qui associe des poutres en acier et une dalle en béton liées ensemble.|A bridge combining steel girders and a concrete slab acting together.
hourdis|Hourdis|Deck slab|Dalle en béton qui forme la plateforme d'un tablier, portée par les poutres.|The concrete slab forming the deck platform, carried by the girders.
entretoise|Entretoise|Cross diaphragm|Poutre transversale qui relie les poutres principales et les maintient.|A cross beam that links the main girders and holds them.
""")
def construction_ponts(s):
    s.separations(3, 3)
    s.rect("encorbellement", 112, 34, 16, 44, CONC)
    for x in (60, 82, 104, 136, 158):
        s.rect("encorbellement", x, 22, 22, 14, CONC)
    s.arrow("encorbellement", 54, 46, 30, 46, REBAR, 2.4, 9)
    s.arrow("encorbellement", 186, 46, 210, 46, REBAR, 2.4, 9)
    s.rect("poussage", 262, 34, 140, 12, CONC)
    for x in (330, 420):
        s.rect("poussage", x, 46, 12, 32, CONC)
    s += R(256, 46, 40, 32, SOIL)
    s.arrow("poussage", 408, 40, 456, 40, REBAR, 3, 11)
    s.path("cintre", "M528,78 Q600,10 672,78", "#8A5A2B", 5)
    for x, y in ((552, 57), (576, 47), (600, 44), (624, 47), (648, 57)):
        s.line("cintre", x, y, x, 78, "#8A5A2B", 2.4)
    s.path("cintre", "M522,72 Q600,-2 678,72", "#A8A29A", 8)
    s.poly("voussoir", [(70, 142), (170, 142), (170, 154), (150, 154), (142, 196), (98, 196), (90, 154), (70, 154)], CONC)
    s.rect(None, 104, 158, 32, 30, PAPER)
    s.rect("clavage", 262, 160, 84, 16, CONC)
    s.rect("clavage", 374, 160, 84, 16, CONC)
    if s.h("clavage"):
        s += R(346, 160, 28, 16, HL, ACCENT_DARK, 3)
    else:
        s += R(346, 160, 28, 16, "#E5E7EB", INK, 1.4, 0, 'stroke-dasharray="4 3"')
    for x in (280, 430):
        s.rect(None, x, 176, 10, 26, CONC)
    s.poly("caisson", [(540, 144), (660, 144), (660, 154), (640, 154), (632, 198), (568, 198), (560, 154), (540, 154)], "#AEB7C2")
    s.rect(None, 574, 160, 52, 30, PAPER)
    s.rect("mixte", 52, 262, 136, 12, CONC)
    for x in (80, 156):
        s.rect("mixte", x - 12, 274, 24, 5, "#475569")
        s.rect("mixte", x - 3, 279, 6, 24, "#475569")
        s.rect("mixte", x - 12, 303, 24, 5, "#475569")
    s.rect("hourdis", 292, 262, 136, 13, CONC)
    for x in (316, 390):
        s.rect(None, x, 275, 14, 32, "#D6D1C4")
    s.rect(None, 532, 262, 136, 10, CONC)
    for x in (552, 634):
        s.rect(None, x, 272, 14, 36, "#D6D1C4")
    s.rect("entretoise", 566, 280, 68, 20, CONC)
    for i, (k, fr, en) in enumerate((("encorbellement", "Encorbellement successif", "Balanced cantilever"),
                                     ("poussage", "Poussage du tablier", "Incremental launching"),
                                     ("cintre", "Cintre", "Arch centring"), ("voussoir", "Voussoir", "Deck segment"),
                                     ("clavage", "Clavage", "Closure pour"), ("caisson", "Poutre-caisson", "Box girder"),
                                     ("mixte", "Pont mixte", "Composite bridge"), ("hourdis", "Hourdis", "Deck slab"),
                                     ("entretoise", "Entretoise", "Cross diaphragm"))):
        s.tag(k, 120 + 240 * (i % 3), 97 + 120 * (i // 3), fr, en, None, "middle")
