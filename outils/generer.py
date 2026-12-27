#!/usr/bin/env python3
"""Construit data/termes.json et un schéma PNG par terme à partir des fichiers scenes_*.py.

Usage :
  python3 outils/generer.py            construit tout
  python3 outils/generer.py --verif    contrôle seulement (sans créer les images)

Nécessite Pillow (pip install pillow) et rsvg-convert (paquet librsvg2-bin).
"""
import importlib
import json
import random
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent
sys.path.insert(0, str(ICI))
from dessin import SCENES, Scene, document, slug  # noqa: E402

for module in sorted(ICI.glob("scenes_*.py")):
    importlib.import_module(module.stem)


def problemes_de_mise_en_page(s):
    """Légendes qui se chevauchent ou qui sortent du cadre."""
    res = []
    for i, ((a1, b1, a2, b2), nom) in enumerate(s.boites):
        if a1 < -2 or b1 < -2 or a2 > 722 or b2 > 362:
            res.append(f"hors cadre : {nom} {(a1, b1, a2, b2)}")
        for (c1, d1, c2, d2), autre in s.boites[i + 1:]:
            if min(a2, c2) - max(a1, c1) > 3 and min(b2, d2) - max(b1, d1) > 3:
                res.append(f"chevauchement : {nom} / {autre}")
    res += [f"point caché par sa légende : {nom}" for nom in s.caches]
    return res


def construire():
    fiches, erreurs, vus, quizzes, restes = [], [], {}, {}, set()
    for categorie, fn, liste in SCENES:
        scene_id = f"{fn.__module__.removeprefix('scenes_')}-{fn.__name__}".replace("_", "-")
        neutres = {}
        for lg in ("fr", "en"):
            neutres[lg] = Scene("", lg)
            fn(neutres[lg])
        # le quiz numérote les noms de la scène dans l'ordre de lecture
        cles = {t["cle"]: t for t in liste}
        vues = {k: (cy // 50, cx) for k, cx, cy in reversed(neutres["fr"].reperes) if k in cles}
        nums = {k: n for n, k in enumerate(sorted(vues, key=vues.get), 1)}
        interdits = {m[:5] for k in nums for m in slug(cles[k]["fr"]).split("-") if len(m) >= 5}
        for langue, suffixe in (("fr", ""), ("en", ".en")):
            quiz = Scene("", langue, nums, interdits)
            fn(quiz)
            quizzes[scene_id + suffixe] = document(quiz, quiz)
        for i, t in enumerate(liste):
            rendus, focus = {}, 0.5
            for lg in ("fr", "en"):
                s = Scene(t["cle"], lg)
                fn(s)
                if i == 0:
                    erreurs += [f"{fn.__name__} ({lg}) : {p}" for p in problemes_de_mise_en_page(s)]
                rendus[lg] = document(s, neutres[lg])
                focus = s.focus if lg == "fr" else focus
            restes |= set(re.findall(r">([^<>]*[éèêàâçîïôûù][^<>]*)</text>", rendus["en"]))
            ident = slug(t["fr"])
            if not s.vu:
                erreurs.append(f"{fn.__name__} : la clé « {t['cle']} » ne colore rien ({t['fr']})")
            if ident in vus:
                erreurs.append(f"terme en double : {t['fr']} ({vus[ident]} et {fn.__name__})")
            vus[ident] = fn.__name__
            for champ in ("fr", "en", "def_fr", "def_en"):
                if any(x in t[champ] for x in (";", "\u2014", "\u2013")):
                    erreurs.append(f"ponctuation à corriger : {t['fr']} ({champ})")
            fiche = {"id": ident, "fr": t["fr"], "en": t["en"], "def_fr": t["def_fr"], "def_en": t["def_en"],
                     "categorie": categorie, "focus": focus, "scene": scene_id, "n": nums.get(t["cle"], 0)}
            fiches.append((fiche, rendus["fr"], rendus["en"]))
    if restes:
        erreurs.append(f"mots français dans la version anglaise : {sorted(restes)[:12]}")
    return fiches, erreurs, quizzes


def ordonner(fiches):
    """Garde l'ordre déjà publié et ajoute les nouveaux termes à la fin, mélangés."""
    fichier = RACINE / "data" / "termes.json"
    anciens = []
    if fichier.exists():
        anciens = [t["id"] for t in json.loads(fichier.read_text(encoding="utf-8"))["termes"]]
    par_id = {f[0]["id"]: f for f in fiches}
    deja = [par_id.pop(i) for i in anciens if i in par_id]
    nouveaux = [par_id[i] for i in sorted(par_id)]
    random.Random(2026).shuffle(nouveaux)
    return deja + nouveaux


def rendre(triplet, dossier):
    """Image de la notification : schéma en français."""
    fiche, svg, _ = triplet
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False, encoding="utf-8") as f:
        f.write(svg)
    sortie = dossier / f"{fiche['id']}.png"
    subprocess.run(["rsvg-convert", "-w", "1024", "-h", "512", f.name, "-o", str(sortie)], check=True)
    Path(f.name).unlink()
    Image.open(sortie).convert("RGB").quantize(colors=192, dither=Image.Dither.NONE).save(sortie, optimize=True)


def ecrire(fichier, donnees):
    fichier.write_text(json.dumps(donnees, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


def main():
    fiches, erreurs, quizzes = construire()
    for e in erreurs:
        print("!", e)
    sans = [f["fr"] for f, _, _ in fiches if not f["n"]]
    print(f"{len(fiches)} termes, {len(SCENES)} scènes, {len(erreurs)} problème(s), {len(sans)} terme(s) hors quiz {sans[:8]}")
    if "--verif" in sys.argv:
        return
    fiches = ordonner(fiches)
    if "--apercu" in sys.argv:
        cible = Path(sys.argv[sys.argv.index("--apercu") + 1])
        ecrire(cible, {"termes": [{**f, "svg": fr} for f, fr, _ in fiches]})
        ecrire(cible.with_name("en.json"), {f["id"]: en for f, _, en in fiches})
        ecrire(cible.with_name("quiz.json"), quizzes)
        return
    contenus = {f"svg/{f['id']}.svg": fr for f, fr, _ in fiches}
    contenus.update({f"svg/{f['id']}.en.svg": en for f, _, en in fiches})
    contenus.update({f"quiz/{k}.svg": v for k, v in quizzes.items()})
    attendus = set(contenus) | {f"img/{f['id']}.png" for f, _, _ in fiches}
    for dossier in ("img", "svg", "quiz", "data"):
        (RACINE / dossier).mkdir(exist_ok=True)
        for ancien in (RACINE / dossier).glob("*.[ps][nv]g"):
            if f"{dossier}/{ancien.name}" not in attendus:
                ancien.unlink()
    for nom, texte in contenus.items():
        (RACINE / nom).write_text(texte, encoding="utf-8")
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(lambda p: rendre(p, RACINE / "img"), fiches))
    ecrire(RACINE / "data" / "termes.json", {"termes": [f for f, _, _ in fiches]})
    print("data, img, svg et quiz à jour")


if __name__ == "__main__":
    main()
