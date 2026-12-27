#!/usr/bin/env python3
"""Construit une version d'aperçu en une page (sans notifications).

Usage : python3 outils/apercu.py DOSSIER_DE_SORTIE
"""
import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sortie = Path(sys.argv[1])
(sortie / "data").mkdir(parents=True, exist_ok=True)
page = (RACINE / "index.html").read_text(encoding="utf-8")
corps = page.split("<!--corps-->")[1].split("<!--/corps-->")[0]
css = (RACINE / "style.css").read_text(encoding="utf-8")
js = (RACINE / "app.js").read_text(encoding="utf-8")
entete = """<title>GéniMot</title>
<meta name="claude:search" content="Dictionnaire illustré de génie civil en français et en anglais. Chaque jour un nouveau terme avec sa définition et un schéma où l'élément est entouré d'orange. On peut chercher et parcourir tous les termes.">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Inter:wght@400;500;600;700&display=swap">
"""
(sortie / "apercu.html").write_text(
    f"{entete}<style>\n{css}</style>\n{corps}\n<script>window.APERCU = true;</script>\n<script>\n{js}</script>\n",
    encoding="utf-8")
subprocess.run([sys.executable, str(RACINE / "outils/generer.py"), "--apercu", str(sortie / "data/termes.json")], check=True)
