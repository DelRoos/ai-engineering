# Relecture expert — `0.0/installer-vscode`

Date : 2 décembre 2026  
Fichiers relus : `lecon.mdx`, `assets/installer-vscode-schema.svg`, `sources.yaml`, `plan.yaml`, `audits/tableau-faits.md`, `../releves-1-decembre-2026.md`, `../releve-code-point.txt`.  
Contrôle automatique : `python outils/contenu.py ../ai-engineer-fabrication/00-fondations/00-preparer-son-pc/03-installer-tes-outils/installer-vscode/lecon.mdx --lecon 0.0 installer-vscode --executer` → `RÉUSSI : 0 bloquant(s), 1 alerte(s)` (1 phrase de 28 mots).  
Volume : 1 732 mots bruts (conforme à la cible de 1 200 à 2 000 mots).

## Bilan

- **Bloquants** : 0
- **Majeurs** : 4
- **Mineurs** : 3

---

## Défauts relevés

- [majeur] `lecon.mdx:15` — Le texte alternatif de l'image décrit une disposition horizontale (« À gauche, Windows … À droite, Ubuntu ») qui contredit le schéma réel — `assets/installer-vscode-schema.svg` place Windows **en haut** (`y="16"`) et Ubuntu (WSL) **en bas** (`y="320"`), comme l'indique d'ailleurs la balise `<desc>` du SVG (« En haut, Windows … En bas, Ubuntu … ») — Aligner le texte alternatif de `lecon.mdx:15` sur le schéma réel : « En haut, Windows … En bas, Ubuntu … ».

- [majeur] `lecon.mdx:11` — « Les extensions s'installent aussi de ce côté[^vscode-wsl-tutoriel]. » est techniquement imprécis, dépasse la source et contredit le mini-exercice 1 (`lecon.mdx:125`) — Toutes les extensions ne s'installent pas côté Ubuntu : l'extension WSL (et les extensions purement visuelles/UI) s'installent côté Windows, comme l'écrit la leçon elle-même à la ligne 125 (« Dans Windows : la fenêtre de VS Code et l'extension WSL »). La citation `f17` de `sources.yaml` (`any extensions that are installed on the WSL side`) ne dit pas que toutes les extensions sont côté WSL — Préciser : « Les extensions liées au code, comme Python, s'installent aussi de ce côté[^vscode-wsl-tutoriel]. » (ou mentionner explicitement l'exception de l'extension WSL).

- [majeur] `lecon.mdx:83` — Nom de variable en français (`ville = "Bafoussam"`) — Non conforme à `AGENTS.md` § 5 : « noms de variables et de fonctions en anglais dès l'étape 0. » — Remplacer par `city = "Bafoussam"` et `print("Bonjour depuis", city)`.

- [majeur] `lecon.mdx:35` et `docs/glossaire.md` — Le terme nouveau `barre d'état` (*status bar*), prévu dans `plan.yaml` (`termes_nouveaux`, catégorie B), n'est ni mis en gras ni accompagné de `(*status bar*)` à sa première apparition (`lecon.mdx:35`), et il est absent de `docs/glossaire.md` — Mettre `**barre d'état** (*status bar*)` en gras avec sa traduction anglaise à la ligne 35, et ajouter l'entrée dans `docs/glossaire.md` (comme demandé par `docs/glossaire.md` et `AGENTS.md` § 5).

- [mineur] `lecon.mdx:31,52-60` — Mélange de relevés entre les versions 1.142 et 1.148 de VS Code — La leçon cite 245 Mo de téléchargement serveur pour la version 1.148 (ligne 60), juste après l'extrait `6d62b1d5...` (lignes 52-55) et juste avant les 631 Mo décompressés sur disque (ligne 60) ; or selon `../releves-1-decembre-2026.md` (ligne 19), le PC de rédaction avait VS Code 1.142 (archive serveur de 217 Mo) et le relevé `../releve-code-point.txt` correspond à cette installation — Préciser que les 631 Mo décompressés (et l'extrait) ont été relevés sur la version 1.142 (ou harmoniser les deux relevés sur la même version).

- [mineur] `lecon.mdx:31` — Phrase de 28 mots (« Dans VS Code 1.142, sa description disait : « Disable and hide built-in AI features provided by GitHub Copilot, including chat and inline suggestions » (relevé le 1er décembre 2026). ») — Signalé par `outils/contenu.py` (`alerte phrases-longues`, limite de 20 mots dans `AGENTS.md` § 5) — Scinder la phrase ou reformuler en français court tout en gardant la référence datée.

- [mineur] `lecon.mdx:64` — Le raccourci ``Ctrl+` `` pour ouvrir le terminal intégré dépend du clavier — Sur un clavier AZERTY francophone (comme au Cameroun), le caractère `` ` `` nécessite `AltGr+7` et ``Ctrl+` `` peut ne pas déclencher le terminal intégré — Préciser que le menu `Terminal > New Terminal` fonctionne sur tous les claviers si le raccourci ne répond pas.

---

## Faits non vérifiés

- **Pages HTML sources (`pages/`)** : le dossier `pages/` n'étant pas présent dans `installer-vscode/`, la fidélité aux pages Microsoft a été vérifiée via `audits/tableau-faits.md`, `sources.yaml` et des recherches web sur `code.visualstudio.com` (le 2 décembre 2026) pour `Copilot CLI`, `weekly releases`, `Add to PATH` et `chat.disableAIFeatures`.
- **Tailles exactes des téléchargements et disques** (289 Mo, 2,6 Mo, 72 Mo / 265 Mo, 245 Mo / 631 Mo, 585 Mo, 294 Mo) : reprises des relevés datés du rédacteur (`../releves-1-decembre-2026.md` et `../releve-code-point.txt`), non re-téléchargées lors de cette relecture.
- **Procédures macOS (`.dmg`) et Linux (`.deb` / `apt`)** : conformes à la documentation officielle Microsoft citée, mais non exécutées sur Mac ou Ubuntu natif pendant cette relecture.
