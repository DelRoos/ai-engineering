# Relecture expert — `0.0/cloner-depot`

Date : 3 décembre 2026

## Contrôles automatiques exécutés

- `python outils/contenu.py ../ai-engineer-fabrication/00-fondations/00-preparer-son-pc/04-recuperer-la-formation/cloner-depot/lecon.mdx --lecon 0.0 cloner-depot --executer` : **0 bloquant, 0 alerte**.
- `python outils/production/sources.py ../ai-engineer-fabrication/00-fondations/00-preparer-son-pc/04-recuperer-la-formation/cloner-depot` : **0 bloquant, 3 alertes `fait-sans-renvoi`**.
- Longueur mesurée : **1 341 mots** hors code et notes de sources (cible : 1 200 à 2 000 mots).

## Constats

### Bloquants

Aucun bloquant.

### Majeurs

- [majeur] `lecon.mdx:17` et `assets/cloner-depot-schema.svg:23` — Incohérence entre le schéma et la leçon sur le dossier cible du clonage — Le schéma SVG indique « Dans ~ (ton dossier Linux) » et son texte alternatif (`lecon.mdx:17`) dit « lancée depuis ton dossier personnel (~) », alors que la leçon (`lecon.mdx:40-44`), l'Exemple 1 (`lecon.mdx:90-92`) et le Mini-exercice 1 (`lecon.mdx:153-155`) demandent de se placer dans `~/projets`. — Mettre à jour le schéma (`Dans ~/projets`) et le texte alternatif ligne 17.
- [majeur] `lecon.mdx:23,56` et `sources.yaml` — Faits sourcés absents de `sources.yaml` — Les affirmations renvoyées à `[^github-cloner-depot]` sur l'onglet **HTTPS** via le bouton **Code**, la simplicité de HTTPS et l'absence de compte/mot de passe pour un dépôt public n'apparaissent dans aucun des faits (`f1`–`f11`) de `sources.yaml` (proximité de 0 % à 25 % dans `audits/tableau-faits.md`). La documentation officielle GitHub confirme bien le bouton **Code** et l'onglet **HTTPS** (vérifié le 3 décembre 2026). — Ajouter ces faits et leurs citations exactes dans `sources.yaml`, puis régénérer `audits/tableau-faits.md`.
- [majeur] `lecon.mdx:56` — Chiffre de taille imprécis, sans renvoi et avec jargon non défini — « ses objets Git pèsent environ 2,5 Mo (relevé le 3 décembre 2026) » déclenche une alerte `fait-sans-renvoi` dans `sources.py`, introduit le terme « objets Git » jamais expliqué au niveau 0.0, et repose sur `git count-objects -vH` (`2.49 MiB`, vérifié localement) qui mesure les objets locaux non packés, pas la taille du téléchargement réseau ni l'espace disque final après extraction. — Remplacer par le poids réel téléchargé / extrait (avec la méthode ou date de relevé claire) sans parler d'« objets Git ».
- [majeur] `lecon.mdx:9,13`, `docs/glossaire.md:82`, `00-fondations/00-preparer-son-pc/fiche.md:83-84` — Terme `cloner` absent du glossaire et incohérence sur `dépôt` — `cloner` (*clone*) est introduit en gras mais absent de `docs/glossaire.md` (signalé par `audits/tableau-faits.md`). De plus, `fiche.md` classe `dépôt` et `cloner` en catégorie A alors que `lecon.mdx` et `docs/glossaire.md` utilisent la catégorie B pour `dépôt`, et `docs/glossaire.md` rattache `dépôt` au module `0.2` au lieu de `0.0`. — Ajouter `cloner` dans `docs/glossaire.md`, passer le module de `dépôt` à `0.0` dans `docs/glossaire.md` et aligner `fiche.md`.
- [majeur] `lecon.mdx` vs `sources.yaml:7` — Cas de la coupure réseau non traité — `sources.yaml` inclut explicitement la question « Que se passe-t-il si le clonage échoue (dossier non vide, mauvaise URL, coupure) ? », mais la coupure réseau n'est abordée nulle part dans `lecon.mdx`, alors qu'elle est critique pour une apprenante sur forfait mobile instable. — Ajouter une explication sourcée (ou un `<Erreur>`) sur le comportement de `git clone` en cas de coupure réseau.
- [majeur] `lecon.mdx:85-110` — Exemples sans sortie affichée et redondants — Conformément à `docs/guide-pedagogique.md` § 1.4, un `<Exemple>` doit montrer une sortie affichée commentée et monter en difficulté. L'Exemple 1 répète sans sortie les commandes déjà montrées aux lignes 40-66 ; l'Exemple 2 n'affiche pas non plus de sortie et fait doublon avec le Mini-exercice 2 (`lecon.mdx:163-178`). — Ajouter des sorties `text` commentées et éviter la répétition directe du corps du cours et du mini-exercice.

### Mineurs

- [mineur] `lecon.mdx:21,23` — Jargon non défini pour le module 0.0 — « protocoles », « **HTTPS** » et « SSH » sont cités sans brève explication en français simple (`docs/guide-pedagogique.md` § 3). — Ajouter une courte définition (« un protocole est une façon de communiquer sur internet », « HTTPS, le protocole web courant des adresses `https://` ») et vérifier si `HTTPS` doit figurer en gras ou en texte normal.
- [mineur] `lecon.mdx:142` — Opérateur `&&` non expliqué — `mkdir -p ~/projets && cd ~/projets` utilise `&&` alors que le reste du cours (lignes 41-43) sépare les commandes sur deux lignes. — Écrire les commandes sur des lignes séparées ou expliquer brièvement `&&`.
- [mineur] `lecon.mdx:128` — Alerte `fait-sans-renvoi` sur le symptôme `Repository not found` — `sources.py` signale cette ligne datée sans renvoi. — Ajouter `[^github-erreurs-clonage]` à la fin de la phrase.
- [mineur] `lecon.mdx:169` — Ponctuation fautive dans `<Solution>` — « `... not an empty directory.` Parce que le dossier existe déjà et n'est pas vide. » isole une subordonnée après un point. — Corriger en « ..., parce que le dossier existe déjà et n'est pas vide. » ou « Le dossier existe déjà et n'est pas vide. ».
- [mineur] `assets/cloner-depot-schema.svg:20,32,33,37,38` — Taille de police sous 14 px sur téléphone — Avec `viewBox="0 0 400 520"`, les textes en `font-size="14"` passent à ~12,6 px sur un écran de 360 px de large (`docs/guide-pedagogique.md` § 1.7 demande 14 px minimum une fois réduit). — Augmenter ces textes à `15` ou `16` (ou réduire la largeur du `viewBox`).

## Faits non vérifiés

- Comportement exact de `git clone` lors d'une coupure réseau en cours de téléchargement (non testé et non sourcé dans `sources.yaml`).
- Poids exact du flux réseau téléchargé lors d'un `git clone https://github.com/DelRoos/ai-engineering.git` depuis GitHub (seule la taille des objets locaux `2.49 MiB` via `git count-objects -vH` a été vérifiée localement).
- Rendu visuel final sur la plateforme Next.js (`visuel.py` non lancé sur ce fichier isolé).
