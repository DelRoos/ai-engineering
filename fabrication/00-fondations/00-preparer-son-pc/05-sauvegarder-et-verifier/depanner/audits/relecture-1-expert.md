# Relecture expert — `0.0/depanner`

Date : 2026-12-03
Fichiers relus :
- `lecon.mdx`
- `sources.yaml`
- `plan.yaml`
- `assets/depanner-schema.svg`
- `audits/tableau-faits.md`

---

## Bloquants

- [bloquant] `lecon.mdx:32` — **Comportement faux du filtre `is:answered`** — Le texte écrit : « Dans la barre de recherche, ajoute le filtre `is:answered`. Il affiche d'abord les discussions qui ont déjà une solution validée[^github-searching-discussions]. » — **Preuve** : `sources.yaml` (`f4` : *"You can search for a discussion that has been answered using the is qualifier."*) et documentation GitHub vérifiée le 3 décembre 2026 indiquent que `is:answered` **filtre** les résultats pour ne garder que les discussions ayant une réponse validée (il ne les trie pas « d'abord »). De plus, cette phrase contredit `lecon.mdx:134` (« `is:answered` filtre les discussions qui ont déjà une réponse validée »). — **Correction attendue** : remplacer « Il affiche d'abord les discussions » par « Il filtre les résultats pour n'afficher que les discussions qui ont déjà une réponse validée ».

---

## Majeurs

- [majeur] `lecon.mdx:1-161` — **Leçon trop courte (en dessous du seuil de 1 200 mots)** — La leçon compte 899 mots hors blocs de code, balises MDX et notes de sources (environ 950 mots en incluant le texte du message de l'Exemple 2). — **Preuve** : `docs/guide-pedagogique.md` § 2 fixe la longueur cible d'une notion entre **1 200 et 2 000 mots** (hors code et notes). Les étapes 1 (quatre suspects) et 4 (carnet de pannes / réseau / limite de l'analogie) restent trop succinctes. — **Correction attendue** : développer le mécanisme pas à pas (par exemple : pourquoi fermer et rouvrir Ubuntu recharge le `PATH`, comment vérifier si on cherche sur une source fiable et non sur un forum non vérifié, comment tenir son carnet de pannes) pour atteindre 1 200 à 2 000 mots utiles sans remplissage.

- [majeur] `assets/depanner-schema.svg:1-30` (appelé à `lecon.mdx:20`) — **Texte du schéma illisible sur un écran de 360 px** — Le SVG déclare `viewBox="0 0 760 360"` avec des textes à `font-size="14"` et `font-size="12"`. — **Preuve** : `docs/guide-pedagogique.md` § 1.7 exige un texte « de 14 px au moins une fois réduit » sur un écran de 360 px de large. Réduit à 360 px (facteur `360 / 760 ≈ 0,47`), `14 px` devient `6,6 px` et `12 px` devient `5,7 px`. — **Correction attendue** : réduire la largeur du `viewBox` (par exemple `viewBox="0 0 380 440"` avec retours à la ligne) ou augmenter la taille des polices pour garantir au moins 14 px effectifs à 360 px de large.

- [majeur] `lecon.mdx:28,38` et `sources.yaml` — **Faits sourcés absents de `sources.yaml` ou dépassant la citation** —
  1. `lecon.mdx:38` (« clique sur **New discussion** à droite. Choisis ensuite une catégorie, puis écris un titre précis[^github-discussions-quickstart] ») n'est couvert par aucun fait dans `sources.yaml` (proximité 0 % dans `audits/tableau-faits.md`), même si la procédure est exacte sur `docs.github.com` (vérifié le 3 décembre 2026).
  2. `lecon.mdx:28` (« Sur GitHub, les guillemets cherchent les mots exacts dans cet ordre[^github-searching-discussions] ») ajoute « dans cet ordre », qui ne figure pas dans la citation `f3` de `sources.yaml` (`"Use quotations around multi-word search terms."`).
  — **Correction attendue** : ajouter dans `sources.yaml` la citation exacte de `github-discussions-quickstart` pour `New discussion` / catégorie / titre, et aligner `lecon.mdx:28` sur la citation (ou extraire la citation complète si elle mentionne l'ordre).

- [majeur] `lecon.mdx:45` — **Imprécision technique sur la coloration syntaxique de `text`** — « Tu peux écrire `text` ou `bash` juste après les trois premiers accents graves[^github-code-blocks]. Cela colore le texte et garde l'alignement des lignes. » — **Preuve** : le langage `bash` applique une coloration syntaxique pour les commandes shell, mais `text` affiche du texte brut sans coloration. — **Correction attendue** : préciser que `bash` colore la syntaxe des commandes et que `text` affiche l'erreur brute en gardant l'alignement des lignes.

---

## Mineurs

- [mineur] `lecon.mdx:72-82` — **Exemple 2 en contradiction visuelle avec la consigne de la ligne 45** — Tout le message d'aide efficace (salutation, contexte, question finale) est placé dans un seul bloc ```` ```text ````, alors que la leçon enseigne d'entourer uniquement la commande et l'erreur avec ```` ``` ````. — **Correction attendue** : présenter le message d'accompagnement en texte (ou citation `>`) et n'entourer que la commande et le message d'erreur dans un bloc ```` ``` ````.

- [mineur] `lecon.mdx:126` — **Format de message d'erreur `zsh` au lieu de `bash`** — Le mini-exercice 1 cite `command not found: ruff`, qui est la sortie de `zsh` (macOS), alors que le module cible Ubuntu/WSL (`bash`), où l'erreur s'écrit `ruff: command not found`. — **Correction attendue** : utiliser `"ruff: command not found"` pour rester cohérent avec Ubuntu/WSL, ou mentionner que le format dépend du shell.

- [mineur] `assets/depanner-schema.svg:8` vs `lecon.mdx:16` — **Décalage entre le texte et le schéma à l'étape 1** — La 4e puce du texte mentionne « La connexion ou le terminal ouvert » (fermer et rouvrir Ubuntu), alors que le schéma indique uniquement « connexion active ». — **Correction attendue** : ajouter « terminal rouvert » dans la case 1 du schéma.

- [mineur] `lecon.mdx:73` — **Alerte `sources.py` sur les versions sans renvoi** — `python outils/production/sources.py` remonte une alerte `fait-sans-renvoi` sur `« Je suis sur Windows 10 avec WSL (Ubuntu 26.04) et Python 3.14.4. »`. Les deux versions existent bien au 3 décembre 2026 (Ubuntu 26.04 LTS sorti le 23 avril 2026, Python 3.14.4 sorti le 7 avril 2026) et figurent dans un exemple fictif, donc l'alerte est bénigne.

---

## Termes à ajouter au glossaire (`docs/glossaire.md`)

- **GitHub Discussions** | Cat. A | Se dit aussi : forum de discussion GitHub | Définition courte : Forum collaboratif intégré à un dépôt GitHub pour poser des questions, échanger et retrouver des solutions validées | Prononciation : « guit-heub dis-keu-cheunz » | Module : `0.0` (section « Outils du développeur », entre `Git` et `git pull`).

*(Les autres expressions en gras listées par `audits/tableau-faits.md` sont des noms de boutons d'interface — `Discussions`, `New discussion` — ou des mises en emphase ; `environnement virtuel` figure déjà dans `docs/glossaire.md`.)*

---

## Faits non vérifiés

- Aucun fait externe critique n'est resté non vérifié : les pages GitHub Docs citées ainsi que les dates de sortie d'Ubuntu 26.04 LTS et Python 3.14.4 ont été vérifiées par recherche web le 3 décembre 2026. Les fichiers `pages/` n'étant pas présents dans le dossier `depanner`, la vérification s'est appuyée sur `sources.yaml`, `audits/tableau-faits.md` et la recherche web.
