# Mettre « GéniMot » en ligne

Temps à prévoir : environ 20 minutes. Tout est gratuit (GitHub Pages et OneSignal).

## Ce que contient le dossier

| Élément | Rôle |
|---|---|
| `index.html`, `app.js`, `style.css` | l'application (terme du jour, quiz, dictionnaire, recherche) |
| `data/termes.json` | les termes et leurs définitions en français et en anglais |
| `svg/` | les schémas affichés dans l'application, en français et en anglais |
| `quiz/` | les schémas à numéros du quiz |
| `img/` | les images des notifications, en français |
| `scripts/envoyer.py` | envoie la notification du jour |
| `.github/workflows/` | lance l'envoi chaque matin |
| `outils/` | les dessins, pour reconstruire les schémas |

## 1. Créer le dépôt

1. Va sur https://github.com/new avec ton compte BelrhitiYoussef.
2. Nom du dépôt : `GeniMot`. Visibilité : **Public**. Clique sur **Create repository**.

## 2. Envoyer les fichiers

Le site de GitHub n'accepte que 100 fichiers à la fois, et il y en a environ 2 000. Utilise donc **GitHub Desktop** (https://desktop.github.com).

1. Décompresse `genimot.zip`.
2. Dans GitHub Desktop : **File > Clone repository**, choisis `GeniMot`.
3. Copie **tout le contenu** du dossier décompressé dans le dossier cloné. N'oublie pas `.github` et `.nojekyll` (sur Mac, affiche les fichiers cachés avec Cmd + Maj + point).
4. En bas à gauche, écris « Première version », clique sur **Commit to main**, puis sur **Push origin**.

## 3. Activer le site

1. Dans le dépôt : **Settings > Pages**.
2. Source : **Deploy from a branch**. Branche : **main**, dossier **/ (root)**. Clique sur **Save**.
3. Après une à deux minutes, l'application est à cette adresse :
   https://belrhitiyoussef.github.io/GeniMot/

## 4. Créer le service de notifications

1. Crée un compte gratuit sur https://onesignal.com.
2. Crée une application nommée « GéniMot », plateforme **Web**, intégration **Custom Code**.
3. Adresse du site (Site URL) : `https://belrhitiyoussef.github.io`
4. Dans **Settings > Keys & IDs**, copie le **OneSignal App ID**.
5. Sur GitHub, ouvre `config.json`, clique sur le crayon, colle l'identifiant entre les guillemets de `"onesignal_app_id": ""`, puis **Commit changes**.

## 5. Ajouter la clé secrète

1. Dans OneSignal, **Settings > Keys & IDs**, crée une **App API Key** et copie-la.
2. Sur GitHub : **Settings > Secrets and variables > Actions > New repository secret**.
3. Nom : `ONESIGNAL_API_KEY`. Valeur : la clé. Clique sur **Add secret**.

Cette clé permet d'envoyer des notifications à tous tes abonnés. Ne la mets jamais dans un fichier du dépôt et ne la partage pas.

## 6. Activer les notifications sur un téléphone

**Android** : ouvre l'adresse dans Chrome, touche **Activer les notifications**, puis **Autoriser**. Tu peux aussi l'ajouter à l'écran d'accueil.

**iPhone** (iOS 16.4 ou plus récent) :
1. Ouvre l'adresse dans **Safari**.
2. Touche **Partager**, puis **Sur l'écran d'accueil**.
3. Ouvre l'application depuis sa nouvelle icône.
4. Touche **Activer les notifications**, puis **Autoriser**.

## 7. Tester

Sur GitHub : onglet **Actions > Notification quotidienne > Run workflow**. La notification doit arriver en moins d'une minute environ. La toucher ouvre la fiche du terme.

## Au quotidien

* Sous la définition, **Faire le quiz** remplace les noms du schéma par des numéros. Il faut retrouver le terme de chaque numéro.
* L'application et les notifications sont en français. La case **Afficher en anglais** passe le terme, la définition, les schémas et le quiz en anglais.
* La notification part chaque jour vers 8 h, heure du Maroc. GitHub a parfois du retard.
* Pour changer l'heure, modifie la ligne `cron` dans `.github/workflows/notification-quotidienne.yml`. `"7 8 * * *"` veut dire 8 h 07, `"30 19 * * *"` voudrait dire 19 h 30.
* Sur **iPhone**, la notification affiche seulement le titre et le texte. Le schéma apparaît en la touchant. Sur **Android**, le schéma s'affiche en dépliant la notification.

## Corriger ou ajouter des termes

* Pour corriger vite une définition, modifie `data/termes.json` sur GitHub.
* Pour une correction durable, modifie la ligne du terme dans `outils/scenes_*.py` (sinon la prochaine reconstruction l'efface), puis lance `python3 outils/generer.py` (il faut Python, Pillow et `rsvg-convert`).
* Chaque nouveau terme a besoin d'un dessin. Le plus simple est de me le demander.

## En cas de problème

| Message ou symptôme | Cause probable |
|---|---|
| « Les notifications ne sont pas encore configurées » | `onesignal_app_id` est vide dans `config.json` |
| « Rien n'a été envoyé » dans Actions | aucun téléphone n'a encore activé les notifications |
| « Clé refusée » dans Actions | le secret `ONESIGNAL_API_KEY` est faux ou mal nommé |
| Pas de bouton sur iPhone | ouvre l'application depuis son icône, pas depuis Safari |

Les définitions sont rédigées pour apprendre le vocabulaire. Pour un calcul ou un dossier, vérifie la valeur dans la norme en vigueur.
