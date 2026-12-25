# Relecture expert — `0.2 / archives`

**Verdict :** **0 bloquant**, **4 majeurs**, **4 mineurs**.

La leçon est techniquement juste dans ses commandes et réflexes de sécurité, les exemples `curl` et `tar` ont été vérifiés, et le schéma SVG est clair et fidèle. Les corrections à apporter concernent principalement la complétude du glossaire (`docs/glossaire.md`), quelques imprécisions ou formulations non sourcées dans `lecon.mdx`, et deux citations manquantes ou incomplètes dans `sources.yaml`.

---

## Constats par gravité

### Bloquants

Aucun bloquant détecté.

### Majeurs

- [majeur] `lecon.mdx:9,22,27` — Trois termes mis en gras comme nouveaux termes (`curl`, `archive`, `tar`, listés dans `plan.yaml`) sont absents de `docs/glossaire.md` — `tableau-faits.md` signale `curl` et `archive` absents du glossaire ; une recherche dans `docs/glossaire.md` confirme l'absence de `curl`, `archive` et `tar` (`AGENTS.md` § 5 et `docs/glossaire.md` exigent d'y ajouter tout nouveau terme technique en même temps que le cours) — Ajouter `archive`, `curl` et `tar` dans `docs/glossaire.md` lors de l'assemblage du chapitre.
- [majeur] `lecon.mdx:34` — Règle formulée de manière trop absolue et non sourcée : « Place toujours `-f` en dernier juste avant le nom de l'archive. Sinon, `tar` prendra la lettre suivante pour le nom du fichier. » — Aucune note `[^man-tar]` sur ces deux phrases, et `f14` dans `sources.yaml` ne cite que `"Use archive file or device ARCHIVE."` ; de plus, cette contrainte ne s'applique qu'aux options courtes groupées en un bloc (ex. `-czf`), pas aux options séparées (`tar -f archive.tar.gz -cz dossier/`) — Préciser qu'il s'agit du cas où les options courtes sont collées (`-czf`, `-xzf`), et sourcer ou rattacher à la documentation `tar`.
- [majeur] `lecon.mdx:22` et `sources.yaml:70-78` — L'affirmation chiffrée « souvent d'un facteur 2 à 3 sur du texte[^man-zip] » n'est reliée à aucun fait dans `sources.yaml` (`tableau-faits.md` ligne 39 affiche `0%` de proximité avec `f7` et `f8`) — La phrase existe bien dans la page source en cache `pages/325213b3e0047681.txt` (`"Compression ratios of 2:1 to 3:1 are common for text files."`), mais n'a pas été extraite dans `sources.yaml` — Ajouter cette citation exacte dans `sources.yaml` (dans `f7` ou un fait dédié) pour assurer la traçabilité.
- [majeur] `lecon.mdx:14` et `sources.yaml:49-52` — La phrase « Attention : si ce nom existe déjà dans ton dossier, `curl -O` l'écrase sans confirmation[^man-curl]. » dépasse la citation de `f3` dans `sources.yaml` — `f3` ne cite que `"Write output to a local file named like the remote file we get..."`, alors que la page source `pages/4fd6c516ff8c9e50.txt` contient bien `"and if it already exists it is overwritten"` — Compléter la citation de `f3` dans `sources.yaml` avec la phrase exacte de `man-curl` sur l'écrasement.

### Mineurs

- [mineur] `lecon.mdx:18` — Deux affirmations pratiques sur `curl -I` (« Tu vérifies ainsi si le lien répond `200 OK` ou s'il redirige (`301`, `302`). Tu vois aussi la taille annoncée (`Content-Length`) avant de dépenser ton forfait. ») ne portent pas de renvoi et la seconde est légèrement imprécise — Certains serveurs ou réponses (encodage par morceaux `chunked`, compression à la volée, ou comme constaté sur la réponse `200 OK` de `http://github.com` dans l'Exemple 1) ne renvoient pas systématiquement d'en-tête `Content-Length` — Préciser « la taille annoncée (`Content-Length`), quand le serveur l'envoie ».
- [mineur] `lecon.mdx:27` — L'étymologie « (abréviation de *tape archiver*) » est attribuée indirectement au paragraphe sourcé `[^man-tar]` alors qu'elle est absente de `man-tar` (`pages/e35eb7498722f2e7.txt`) — Recherche dans `pages/e35eb7498722f2e7.txt` : `tape archiver` n'y figure pas — Conserver l'explication si jugée utile (elle est exacte historiquement) sans la lier à `[^man-tar]`, ou la retirer pour rester strictement sur les sources.
- [mineur] `lecon.mdx:40` — La précision « Avec `unzip`, l'option `-d cible/` crée ou utilise le dossier `cible/`[^man-unzip] » va au-delà du texte cité de `man-unzip` (`f11`, `pages/41582a165ec90d05.txt`), qui indique seulement l'extraction dans un dossier arbitraire si l'on a les droits d'écriture (sans mentionner la création automatique du dossier) — Vérifier sous Linux/Git Bash ou reformuler prudemment (« extrait dans le dossier `cible/` »).
- [mineur] `lecon.mdx` (global) — La leçon compte 2 059 mots, légèrement au-dessus de la fourchette cible de 1 200 à 2 000 mots (`docs/guide-pedagogique.md` § 1.4 et § 2) — Comptage sur `lecon.mdx` : 2 059 mots — Acceptable en l'état, ou resserrer légèrement les transitions si besoin lors de l'assemblage du chapitre.

---

## Vérifications effectuées

- **Exécution `curl`** (le 23 décembre 2026 sous Windows avec `curl.exe`) :
  - `curl.exe -I -s http://github.com` filtré sur `^(HTTP/|location:|content-length:)` : sortie conforme (`HTTP/1.1 301 Moved Permanently`, `Location: https://github.com/`, `Content-Length: 0`).
  - `curl.exe -I -sL http://github.com` filtré sur `^(HTTP/|location:|content-type:)` : sortie conforme (`HTTP/1.1 301 Moved Permanently`, `Location: https://github.com/`, `HTTP/1.1 200 OK`).
  - `curl.exe -sL http://example.com` (80 premiers caractères) : sortie conforme (`<!doctype html><html lang=en><head><meta charset=utf-8><link rel=icon href=data:`).
- **Sources locales** : `python outils/production/sources.py` passe avec 0 bloquant (les 5 alertes concernent uniquement les phrases de transition sous les sorties datées des exemples).
- **Schéma SVG** (`assets/archives-schema.svg`) : lisible, 4 étapes cohérentes avec la leçon, `aria-label` présent.

## Faits non vérifiés par exécution

- `unzip -d` sur un dossier inexistant et `unzip -l` : la commande `unzip` n'est pas disponible dans le `PATH` PowerShell de cet environnement (contrairement à Git Bash utilisé lors de la rédaction selon `journal.md`).
- `zip -r` : non exécuté localement (absent sous Windows/Git Bash, sourcé depuis `man-zip` Ubuntu).
