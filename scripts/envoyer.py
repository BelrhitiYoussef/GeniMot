#!/usr/bin/env python3
"""Envoie la notification du terme du jour avec OneSignal.

Variables d'environnement :
  ONESIGNAL_API_KEY  clé « App API Key » (secret GitHub)
  URL_SITE           adresse de l'application (déduite du dépôt GitHub si absente)
  TEST               "true" pour pouvoir renvoyer le même jour
Option :
  --essai            affiche la requête sans rien envoyer
"""
import json
import os
import sys
import urllib.error
import urllib.request
import uuid
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

RACINE = Path(__file__).resolve().parent.parent
API = "https://api.onesignal.com/notifications"
# Nom du groupe « tous les abonnés » : il diffère selon l'âge du compte OneSignal.
SEGMENTS = ["Total Users", "Total Subscriptions", "Subscribed Users"]


def lire(chemin):
    return json.loads((RACINE / chemin).read_text(encoding="utf-8"))


def adresse_du_site(cfg):
    url = os.environ.get("URL_SITE") or cfg.get("url_site")
    if not url:
        depot = os.environ.get("GITHUB_REPOSITORY", "")
        if "/" not in depot:
            sys.exit("Renseigne url_site dans config.json.")
        compte, nom = depot.split("/")
        url = f"https://{compte.lower()}.github.io/"
        if nom.lower() != f"{compte.lower()}.github.io":
            url += f"{nom}/"
    return url.rstrip("/") + "/"


def message(t, base, app_id):
    return {
        "app_id": app_id,
        "target_channel": "push",
        "headings": {"en": f"GéniMot : {t['fr']}", "fr": f"GéniMot : {t['fr']}"},
        "contents": {"en": t["def_fr"], "fr": t["def_fr"]},  # tout en français, "en" est la clé obligatoire
        "url": f"{base}?t={t['id']}",
        "chrome_web_image": f"{base}img/{t['id']}.png",
        "chrome_web_icon": f"{base}icons/icon-192.png",
        "ttl": 43200,
    }


def poster(corps, cle):
    requete = urllib.request.Request(
        API, data=json.dumps(corps).encode(), method="POST",
        headers={"Content-Type": "application/json; charset=utf-8", "Authorization": f"Key {cle}"})
    try:
        with urllib.request.urlopen(requete, timeout=30) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        return e.code, {"errors": e.read().decode(errors="replace")}


def main():
    cfg = lire("config.json")
    termes = lire("data/termes.json")["termes"]
    maintenant = datetime.now(ZoneInfo(cfg["fuseau"]))
    aujourdhui = maintenant.date()
    # rappel du soir parti en retard, après minuit : garder le mot de la veille
    if os.environ.get("SOIR", "").lower() == "true" and maintenant.hour < 12:
        aujourdhui = date.fromordinal(aujourdhui.toordinal() - 1)
    numero = max(0, (aujourdhui - date.fromisoformat(cfg["date_debut"])).days)
    terme = termes[numero % len(termes)]
    base = adresse_du_site(cfg)
    corps = message(terme, base, cfg["onesignal_app_id"])
    soir = os.environ.get("SOIR", "").lower() == "true"
    if soir:  # rappel du soir : juste le mot du jour
        titre = "GéniMot"
        texte = f"Vous vous souvenez de : {terme['fr']} ?\nBonne nuit 🌙"
        corps["headings"] = {"en": titre, "fr": titre}
        corps["contents"] = {"en": texte, "fr": texte}
    if "--essai" in sys.argv:
        print(json.dumps(corps, ensure_ascii=False, indent=2))
        return
    cle = os.environ.get("ONESIGNAL_API_KEY", "").strip()
    if not cle or not cfg["onesignal_app_id"]:
        # Tant que rien n'est réglé, on s'arrête sans erreur pour éviter un courriel d'échec chaque matin.
        print("Il manque la clé ONESIGNAL_API_KEY (secret GitHub) ou onesignal_app_id (config.json). Rien n'est envoyé.")
        return
    test = os.environ.get("TEST", "").lower() == "true"
    for segment in SEGMENTS:
        corps["included_segments"] = [segment]
        # Une même clé empêche d'envoyer deux fois la notification du jour.
        corps["idempotency_key"] = str(uuid.uuid4() if test else
                                       uuid.uuid5(uuid.NAMESPACE_URL, f"{base}{aujourdhui}{segment}{'soir' if soir else ''}"))
        statut, reponse = poster(corps, cle)
        if reponse.get("id"):
            print(f"Envoyé : {terme['fr']} ({terme['en']}), groupe {segment}.")
            return
        print(f"Groupe {segment} : réponse {statut} {reponse.get('errors')}")
        if statut in (401, 403):
            sys.exit("Clé refusée. Vérifie le secret ONESIGNAL_API_KEY et l'identifiant de l'application.")
    sys.exit("Rien n'a été envoyé. Vérifie qu'au moins un téléphone a activé les notifications.")


if __name__ == "__main__":
    main()
