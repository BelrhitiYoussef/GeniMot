"""Primitives de dessin et registre des scènes.

Une scène est un schéma qui montre plusieurs éléments légendés. Pour chaque terme,
la scène est redessinée en couleurs réelles, l'élément correspondant entouré d'orange.

Fiche d'un terme : cle|Terme FR|Term EN|Définition FR|Definition EN
La clé désigne l'élément de la scène qui sera entouré.
"""
import difflib
import math
import random
import re
import unicodedata

from PIL import ImageFont

W, H = 720, 360
PAPER, GRID, INK, MUTED = "#FBFAF6", "#EDE9DF", "#1F2933", "#66707D"
ACCENT, ACCENT_DARK, HL, HL_BG = "#E8730C", "#A84D03", "#F8B368", "#FFEFD9"
LOAD, REBAR, WATER, GREEN = "#1C5D99", "#B3261E", "url(#eau)", "#5A8F3C"
STEEL, ASPHALT, CONC, SOIL, ROCK = "url(#metal)", "url(#asphalte)", "url(#beton)", "url(#sol)", "url(#roc)"
BRICK, WOOD, GLASS, PALE = "url(#brique)", "url(#bois)", "url(#verre)", "#F1EDE4"
ARMA = "#8B4A2B"  # acier à béton, couleur rouille
COTE = "<!--cote-->"
FONT = "Inter, Roboto, Helvetica, Arial, sans-serif"


def _motif(ident, fond, contenu="", larg=48, haut=48):
    return (f'<pattern id="{ident}" width="{larg}" height="{haut}" patternUnits="userSpaceOnUse">'
            f'<rect width="{larg}" height="{haut}" fill="{fond}"/>{contenu}</pattern>')


def _motifs():
    rnd = random.Random(7)

    def grains(n, couleurs, rmin, rmax):
        return "".join(f'<circle cx="{rnd.uniform(rmax, 48 - rmax):.1f}" cy="{rnd.uniform(rmax, 48 - rmax):.1f}" '
                       f'r="{rnd.uniform(rmin, rmax):.1f}" fill="{rnd.choice(couleurs)}"/>' for _ in range(n))

    d = {
        "beton": _motif("beton", "#BDBAB2", grains(34, ["#918D84", "#D5D2CA", "#7E7A72", "#A9A59C"], .6, 2.1)),
        "sol": _motif("sol", "#B29066", grains(44, ["#89673F", "#C9AB80", "#9A7652", "#765838"], .6, 2)),
        "sable": _motif("sable", "#E0C692", grains(48, ["#C7A66D", "#EFDCB2", "#B8965E"], .5, 1.2)),
        "argile": _motif("argile", "#B5704E", grains(20, ["#9B5A3E", "#C78562"], .7, 1.8)),
        "gravier": _motif("gravier", "#8D8577", grains(30, ["#BDB7AA", "#A59E90", "#D2CDC2", "#6F685C"], 2, 4.8)),
        "roc": _motif("roc", "#928A7E",
                      '<path d="M0 10L14 4L26 14L22 28L8 30L0 22Z" fill="#A49C90"/>'
                      '<path d="M28 30L42 24L48 34L40 46L26 42Z" fill="#847C70"/>'
                      '<path d="M0 10L14 4L26 14L48 8M26 14L22 28L28 30L42 24L48 34M22 28L8 30L12 48M8 30L0 22'
                      'M28 30L26 42L30 48M26 42L40 46" fill="none" stroke="#5F594F" stroke-width="1.1"/>'),
        "brique": _motif("brique", "#D8CEC0",
                         '<path d="M1 1.5H19V10.5H1ZM31 13.5H40V22.5H31ZM0 13.5H9V22.5H0Z" fill="#B4553A"/>'
                         '<path d="M21 1.5H39V10.5H21Z" fill="#A84B32"/><path d="M11 13.5H29V22.5H11Z" fill="#BE6446"/>',
                         40, 24),
        "bois": _motif("bois", "#BD8A54",
                       '<path d="M0 3q20-3 40 0t40 0M0 9q20 3 40 0t40 0M0 13q20-2 40 0t40 0" fill="none" stroke="#93653B"/>'
                       '<path d="M0 6q20 2 40 0t40 0" fill="none" stroke="#D2A571" stroke-width="1.4"/>', 80, 16),
        "asphalte": _motif("asphalte", "#43464C", grains(48, ["#666A72", "#303237", "#80848C"], .6, 1.6)),
        "herbe": _motif("herbe", "#729E48", '<path d="M4 14l2-7 1 7M16 8l2-6 1 6M28 16l3-8v8M38 9l1-6 2 6" '
                        'stroke="#4E7A2E" stroke-width="1.2" fill="none"/>', 44, 18),
        "metal": _motif("metal", "#98A1AD", '<path d="M2 0V8" stroke="#B1BAC5" stroke-width="2"/>'
                        '<path d="M6 0V8" stroke="#858E9A" stroke-width="1.4"/>', 8, 8),
        "metal_clair": _motif("metal_clair", "#CAD0D8", '<path d="M2 0V8" stroke="#DEE3E9" stroke-width="2"/>'
                              '<path d="M6 0V8" stroke="#B9C0CA" stroke-width="1.2"/>', 8, 8),
        "verre": _motif("verre", "#BFE0F2", '<path d="M-6 30L30-6M6 42L42 6" stroke="#E6F5FC" stroke-width="5"/>', 36, 36),
        "eau": '<linearGradient id="eau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="360">'
               '<stop offset="0" stop-color="#A8D8F3"/><stop offset="1" stop-color="#4F96CA"/></linearGradient>',
    }
    return d


DEFS = _motifs()

# couleurs « schéma » des scènes remplacées par la matière qu'elles représentent
MATIERES = {"#A9D3EE": "url(#eau)", "#D9C7A0": SOIL, "#E9D9B4": "url(#sable)", "#CBAF7A": "url(#sable)",
            "#C9906F": "url(#argile)", "#B8B2A6": "url(#gravier)", "#C9C3B6": CONC, "#C4BDAF": CONC,
            "#D6D1C4": CONC, "#C79A5B": WOOD, "#D99A78": "#B65B3D", "#E7D3B1": "#D9B988",
            "#94A3B8": STEEL, "#CBD5E1": "url(#metal_clair)", "#C9CED6": "url(#metal_clair)"}
SANS = re.compile(r' (?:stroke-dasharray|fill-opacity|stroke-opacity|opacity)="[^"]*"')


def matiere(bout):
    bout = re.sub(r'fill="(#[0-9A-Fa-f]{6})"', lambda m: f'fill="{MATIERES.get(m[1].upper(), m[1])}"', bout)
    return bout.replace('stroke="#C9C3B6"', 'stroke="#B4B0A7"')


def contour(bout, couleur, plus):
    """Copie d'une forme réduite à son trait, plus épais, pour dessiner un liseré dessous."""
    if bout.startswith("<text"):
        return ""
    bout = SANS.sub("", bout).replace(' stroke-linecap="butt"', "")
    bout = re.sub(r'fill="[^"]*"', 'fill="none"', bout)
    bout = re.sub(r'stroke="[^"]*"', f'stroke="{couleur}"', bout)
    return re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{float(m[1]) + plus:g}"', bout)


def composer(s, neutre):
    """Couleurs réelles partout, puis un liseré orange autour de l'élément du terme."""
    sortie, dessus = [], []
    ecarts = difflib.SequenceMatcher(None, neutre.dessin, s.dessin, autojunk=False)
    for op, i1, i2, j1, j2 in ecarts.get_opcodes():
        cibles = []
        if op in ("replace", "insert"):
            for bout in s.dessin[j1:j2]:
                trait_ajoute = op == "insert" and 'fill="none"' in bout and (ACCENT in bout or ACCENT_DARK in bout)
                (dessus if bout.startswith(COTE) or trait_ajoute else cibles).append(bout)
        if cibles:
            sortie.append('<g stroke-linejoin="round" stroke-linecap="round">'
                          + "".join(contour(x, "#FF6A00", 10) for x in cibles)
                          + "".join(contour(x, "#FFFFFF", 3.6) for x in cibles) + "</g>")
        sortie.extend(map(matiere, neutre.dessin[i1:i2]))
    return "".join(sortie + dessus)


def _police(nom, taille):
    try:
        return ImageFont.truetype(f"/usr/share/fonts/opentype/inter/{nom}.otf", taille)
    except OSError:
        return None


F_GRAS = _police("Inter-Bold", 165)
F_ITAL = _police("Inter-MediumItalic", 135)


def largeur(txt, police, taille):
    return police.getlength(txt) / 10 if police else len(txt) * taille * 0.56


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def R(x, y, w, h, fill, stroke=INK, sw=1.6, rx=0, extra=""):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}" {extra}/>')


def P(pts, fill, stroke=INK, sw=1.6, extra=""):
    s = " ".join(f"{x},{y}" for x, y in pts)
    return f'<polygon points="{s}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def L(x1, y1, x2, y2, stroke=INK, sw=1.6, dash=None, cap="butt"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" '
            f'stroke-width="{sw}" stroke-linecap="{cap}"{d}/>')


def PATH(d, stroke=INK, sw=1.6, fill="none", dash=None, extra=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da} {extra}/>'


def CIRC(x, y, r, fill, stroke=INK, sw=1.4):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def T(x, y, s, size=16, fill=INK, weight=600, anchor="start", italic=False, halo=True):
    st = ' font-style="italic"' if italic else ""
    base = f'x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}"{st}'
    out = ""
    if halo:
        out += (f'<text {base} fill="{PAPER}" stroke="{PAPER}" stroke-width="4.5" '
                f'stroke-linejoin="round">{esc(s)}</text>')
    return out + f'<text {base} fill="{fill}">{esc(s)}</text>'


def head(x, y, ang, color, size):
    p1 = (round(x - size * math.cos(ang - 0.45), 1), round(y - size * math.sin(ang - 0.45), 1))
    p2 = (round(x - size * math.cos(ang + 0.45), 1), round(y - size * math.sin(ang + 0.45), 1))
    return P([(x, y), p1, p2], color, color, 0.5)


def arrow(x1, y1, x2, y2, color=LOAD, sw=2.4, size=10):
    ang = math.atan2(y2 - y1, x2 - x1)
    ex, ey = x2 - 0.7 * size * math.cos(ang), y2 - 0.7 * size * math.sin(ang)
    return L(x1, y1, round(ex, 1), round(ey, 1), color, sw) + head(x2, y2, ang, color, size)


def udl(x1, x2, y1, y2, n, color=LOAD):
    out = L(x1, y1, x2, y1, color, 2.4)
    for i in range(n):
        x = round(x1 + i * (x2 - x1) / (n - 1), 1)
        out += arrow(x, y1, x, y2, color, 2, 8)
    return out


def ground(x1, x2, y):
    out = L(x1, y, x2, y, INK, 2)
    for x in range(int(x1) + 6, int(x2), 12):
        out += L(x, y, x - 6, y + 7, INK, 1)
    return out


def pin(x, y):
    return (P([(x, y), (x - 15, y + 24), (x + 15, y + 24)], "#C9CED6")
            + ground(x - 22, x + 22, y + 24) + CIRC(x, y, 4, PAPER))


def roller(x, y):
    return (P([(x, y), (x - 14, y + 17), (x + 14, y + 17)], "#C9CED6")
            + CIRC(x - 7, y + 21, 4, PAPER) + CIRC(x + 7, y + 21, 4, PAPER)
            + ground(x - 22, x + 22, y + 26) + CIRC(x, y, 4, PAPER))


# mots écrits dans certains dessins, traduits pour la version anglaise
LEGENDES_EN = {"Banc de préfabrication": "Casting bed", "Coupe A-A": "Section A-A", "Coupe d'une dalle": "Slab section",
               "Coupe de la gaine": "Duct section", "Grains": "Grains", "Séjour": "Living room",
               "Toiture vue de dessus": "Roof plan", "Vue en plan": "Plan view", "carotte": "core",
               "ciment + sable + eau": "cement + sand + water", "dedans": "inside", "dehors": "outside",
               "λ grand": "high λ", "λ petit": "low λ",
               "Eau": "Water", "T = 100 ans": "T = 100 years"}


class Scene:
    def __init__(self, cle, langue="fr", quiz=None, interdits=()):
        """`quiz` : {clé: numéro} pour remplacer les noms par des numéros."""
        self.cle, self.langue, self.quiz, self.interdits = cle, langue, quiz, set(interdits)
        self.reperes = []
        self.dessin, self.legendes, self.boites = [], [], []
        self.caches = []  # points de rappel cachés par leur légende
        self.vu = False
        self.focus = 0.5

    def __iadd__(self, svg):
        self.dessin.append(svg)
        return self

    def h(self, cles):
        """Vrai si l'élément (une ou plusieurs clés séparées par des espaces) est celui du terme."""
        if cles and self.cle in cles.split():
            self.vu = True
            return True
        return False

    def c(self, k, sinon=INK, accent=ACCENT):
        return accent if self.h(k) else sinon

    def f(self, k, sinon, accent=HL):
        return accent if self.h(k) else sinon

    # formes mises en évidence quand leur clé est celle du terme
    def beton(self, x, y, w, h, k=None):
        if self.h(k):
            self += R(x, y, w, h, CONC, ACCENT_DARK, 2.6)
        else:
            self += R(x, y, w, h, CONC)

    def rect(self, k, x, y, w, h, fill="#FFFFFF", stroke=INK, sw=1.6, rx=0, extra=""):
        if self.h(k):
            fill, stroke, sw = HL, ACCENT_DARK, max(sw, 2.4)
        self += R(x, y, w, h, fill, stroke, sw, rx, extra)

    def poly(self, k, pts, fill, stroke=INK, sw=1.6, extra=""):
        if self.h(k):
            fill, stroke, sw = HL, ACCENT_DARK, max(sw, 2.4)
        self += P(pts, fill, stroke, sw, extra)

    def line(self, k, x1, y1, x2, y2, color=INK, sw=2, dash=None, cap="butt"):
        if self.h(k):
            color, sw = ACCENT, sw + 1.8
        self += L(x1, y1, x2, y2, color, sw, dash, cap)

    def path(self, k, d, color=INK, sw=2, fill="none", dash=None, extra=""):
        if self.h(k):
            color, sw = ACCENT, sw + 1.8
            if fill != "none":
                fill = HL
        self += PATH(d, color, sw, fill, dash, extra)

    def circ(self, k, x, y, r, fill="#FFFFFF", stroke=INK, sw=1.4):
        if self.h(k):
            fill, stroke, sw = HL, ACCENT_DARK, 2.4
        self += CIRC(x, y, r, fill, stroke, sw)

    def arrow(self, k, x1, y1, x2, y2, color=LOAD, sw=2.4, size=10):
        if self.h(k):
            color, sw, size = ACCENT, sw + 1.4, size + 2
        self += arrow(x1, y1, x2, y2, color, sw, size)

    def dim(self, k, x1, y1, x2, y2, texte="", dx=0, dy=-7, anchor="middle"):
        """Ligne de cote avec flèches aux deux bouts."""
        col, sw = (ACCENT, 2.8) if self.h(k) else (INK, 1.2)
        ang = math.atan2(y2 - y1, x2 - x1)
        nx, ny = round(-math.sin(ang) * 7, 1), round(math.cos(ang) * 7, 1)
        trace = L(x1, y1, x2, y2, PAPER, sw + 3) + L(x1, y1, x2, y2, col, sw)
        trace += head(x2, y2, ang, col, 8) + head(x1, y1, ang + math.pi, col, 8)
        trace += "".join(L(x - nx, y - ny, x + nx, y + ny, col, sw) for x, y in ((x1, y1), (x2, y2)))
        self += (COTE if col == ACCENT else "") + trace
        if texte:
            self.legendes.append(T((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, texte, 15,
                                   ACCENT_DARK if col == ACCENT else INK, 700, anchor))

    def txt(self, x, y, texte, size=15, fill=INK, weight=600, anchor="start", k=None, italic=False):
        hl = self.h(k)
        if self.quiz is not None:  # pas de mot qui donne une réponse du quiz
            mots = {m[:5] for m in slug(texte).split("-") if len(m) >= 5}
            if set((k or "").split()) & set(self.quiz) or mots & self.interdits:
                return
        if self.langue == "en":
            texte = LEGENDES_EN.get(texte, texte)
        if hl:
            fill = ACCENT_DARK
        self.legendes.append(T(x, y, texte, size, fill, weight, anchor, italic))

    def tag(self, k, x, y, fr, en, to=None, anchor="start", color=INK):
        """Légende dans une seule langue, avec trait de rappel vers le point `to`."""
        texte = fr if self.langue == "fr" else en
        w = largeur(texte, F_GRAS, 16.5)
        x0 = {"start": x, "middle": x - w / 2, "end": x - w}[anchor]
        bx1, by1, bx2, by2 = round(x0 - 6), y - 11, round(x0 + w + 6), y + 17
        self.boites.append(((bx1, by1, bx2, by2), texte))
        mx, my = (bx1 + bx2) // 2, (by1 + by2) // 2
        self.reperes.append((k, mx, my))
        hl = self.h(k)
        if hl:
            self.focus = round((mx + to[0]) / 2 / W if to else mx / W, 2)
        out = ""
        numero = self.quiz.get(k) if self.quiz else None
        if numero:
            if to:
                out += L(mx, my, *to, PAPER, 4) + L(mx, my, *to, "#3F4854", 1.6) + CIRC(*to, 4.2, INK, PAPER, 1)
            out += CIRC(mx, my, 15, "#FFFFFF", INK, 2.4) + T(mx, my + 6, str(numero), 17, INK, 700, "middle", halo=False)
            self.legendes.append(out)
            return
        if to:
            tx, ty = to
            if ty < by1 - 6 and bx1 - 45 < tx < bx2 + 45:
                sx, sy = min(max(tx, bx1 + 12), bx2 - 12), by1 + 2
            elif ty > by2 + 4 and bx1 - 45 < tx < bx2 + 45:
                sx, sy = min(max(tx, bx1 + 12), bx2 - 12), by2 - 1
            elif tx > bx2:
                sx, sy = bx2, my
            elif tx < bx1:
                sx, sy = bx1, my
            else:  # point tout près de la légende : trait court par le haut ou le bas
                sx, sy = min(max(tx, bx1 + 12), bx2 - 12), by1 + 2 if ty < my else by2 - 1
            if bx1 - 2 <= tx <= bx2 + 2 and by1 - 2 <= ty <= by2 + 2:
                self.caches.append(texte)
            out += L(sx, sy, tx, ty, PAPER, 4.8 if hl else 3.6)
            out += L(sx, sy, tx, ty, ACCENT if hl else "#3F4854", 2.2 if hl else 1.3)
            out += CIRC(tx, ty, 3.6, ACCENT if hl else INK, PAPER, 1)
        if hl:
            out += R(bx1, by1, bx2 - bx1, by2 - by1, HL_BG, ACCENT, 2.2, 7)
            color = ACCENT_DARK
        out += T(x, y + 9, texte, 16.5, color, 700, anchor, halo=not hl)
        self.legendes.append(out)

    def colonne(self, cote, items, y0=26, pas=None):
        """Légendes empilées à gauche ("g") ou à droite ("d") : (cle, fr, en, point)."""
        pas = pas or min(58, (316 - y0) / max(1, len(items) - 1) + 0.1)
        x, anchor = (14, "start") if cote == "g" else (706, "end")
        for i, (k, fr, en, to) in enumerate(items):
            self.tag(k, x, round(y0 + i * pas), fr, en, to, anchor)

    def separations(self, colonnes, lignes):
        for i in range(1, colonnes):
            self += L(i * W // colonnes, 10, i * W // colonnes, H - 10, "#C9C3B4", 1.5, "6 6")
        for j in range(1, lignes):
            self += L(10, j * H // lignes, W - 10, j * H // lignes, "#C9C3B4", 1.5, "6 6")


def document(s, neutre=None):
    grille = "".join(L(x, 0, x, H, GRID, 1) for x in range(24, W, 24))
    grille += "".join(L(0, y, W, y, GRID, 1) for y in range(24, H, 24))
    corps = (composer(s, neutre) if neutre else "".join(s.dessin)) + "".join(s.legendes)
    defs = "".join(DEFS.get(i, "") for i in sorted(set(re.findall(r"url\(#(\w+)\)", corps))))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'font-family="{FONT}"><defs>{defs}</defs><rect width="{W}" height="{H}" fill="{PAPER}"/>{grille}{corps}</svg>')


SCENES = []


def scene(categorie, termes):
    def deco(fn):
        fiches = []
        for ligne in termes.strip().splitlines():
            cle, fr, en, def_fr, def_en = [c.strip() for c in ligne.split("|")]
            fiches.append({"cle": cle, "fr": fr, "en": en, "def_fr": def_fr, "def_en": def_en})
        SCENES.append((categorie, fn, fiches))
        return fn
    return deco


def slug(texte):
    texte = texte.lower().replace("œ", "oe").replace("æ", "ae")
    texte = unicodedata.normalize("NFKD", texte).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", texte).strip("-")
