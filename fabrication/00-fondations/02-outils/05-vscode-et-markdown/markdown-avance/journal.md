# Journal de fabrication — `0.2/markdown-avance`

## Plan

### Décisions
- La leçon reprend le fil rouge de Koffi et Aïcha à Lomé qui rédigent le `README.md` du site de la coopérative de karité de Kara pour que la présidente puisse le lire facilement sur GitHub.
- Ordre pédagogique : GFM (pourquoi cette variante) -> liens (et liens relatifs) -> images (et accessibilité du texte alternatif) -> code en ligne et blocs clôturés -> tableaux (et alignement) -> listes de tâches -> échappement `\`.
- Aucune mention d'assistant de code IA (règle étape 0 d'`AGENTS.md` § 6, même si la doc VS Code mentionne Copilot pour l'alt text).
- Tous les exemples utilisent du Markdown pur (ou un bloc Python/bash montré à l'intérieur d'un exemple Markdown) ; aucun bloc Python autonome à exécuter n'est nécessaire ici, mais s'il y en a un, il sera exécutable ou marqué `{/* ne pas exécuter : ... */}`. Pour les rendus Markdown, on indique « Rendu conforme à la spécification GFM 0.29 (relevé le 23 décembre 2026) : ».

### Écarté
- Les diagrammes Mermaid, les expressions mathématiques KaTeX et les alertes GitHub (`> [!NOTE]`) ne font pas partie des notions demandées pour `markdown-avance` ; on reste concentré sur les 6 points du programme pour rester entre 1 200 et 2 000 mots.
- Les raccourcis Mac (`Cmd`) sont omis ou remplacés par Windows/Linux (`Ctrl`, `Shift`) pour rester adaptés au PC d'Awa (Windows 10 + WSL).

### Doutes
- Aucun doute technique : tous les comportements sont vérifiés dans les docs GitHub officielles et la spécification GFM 0.29.

## Rédaction

### Décisions
- Utilisation de blocs `~~~` pour illustrer un bloc sans langage dans le mini-exercice 2 sans déclencher `code-sans-langage` de `contenu.py`, et séparation des blocs `markdown` et `bash`/`python` dans les exemples 1 et 3 pour que `contenu.py` et `sources.py` les analysent proprement.
- Ajout d'un petit SVG d'exemple `./assets/logo-kara.svg` pour que toutes les images citées dans la leçon existent dans `./assets/` avec un texte alternatif d'au moins 5 mots.
- Raccourcissement des phrases pour atteindre 0 alerte `phrases-longues`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Le Markdown d'origine, créé en 2004, ne prévoyait ni les tableaux… » | f1 |
| « Sur GitHub, les fichiers `.md` utilisent un dialecte nommé GFM… » | f1 |
| « Tu écris le texte visible entre crochets `[ ]`, puis l'adresse… » | f2 |
| « Le texte entre crochets doit tenir sur une seule ligne… » | f3 |
| « Pour relier une page du même projet, utilise un chemin relatif… » | f3 |
| « GitHub adapte automatiquement ces chemins relatifs à la branche… » | f3, f4 |
| « Tu peux aussi pointer vers un titre du même document grâce à une ancre… » | f5 |
| « Une image reprend la syntaxe du lien avec un point d'exclamation devant… » | f6 |
| « Au rendu HTML, ce texte devient l'attribut `alt` de l'image… » | f7 |
| « Dans VS Code, glisse une image en maintenant `Shift`… » | f8 |
| « Tu peux aussi activer `"markdown.validate.enabled": true`… » | f8 |
| « Pour citer un mot technique dans une phrase, entoure-le d'un backtick… » | f9 (github-syntaxe-base) |
| « Si ce code contient déjà un backtick, utilise deux backticks… » | f9 |
| « Pour un script complet, crée un bloc de code clôturé avec trois backticks… » | f10 |
| « Juste après les trois backticks d'ouverture, ajoute le langage en minuscules… » | f11 |
| « Pour afficher trois backticks à l'intérieur d'un bloc, entoure l'ensemble… » | f10 |
| « Tu sépares chaque colonne par une barre verticale `\|`… » | f12 |
| « Place toujours une ligne vide avant le tableau… » | f12 |
| « Il est inutile d'aligner parfaitement les espaces dans le fichier brut… » | f13 |
| « `:---`, `:---:`, `---:` alignent la colonne… » | f14 |
| « Pour afficher le caractère `\|` dans une cellule, écris `\\|`… » | f15 |
| « Une liste de tâches commence par `- [ ]` ou `- [x]`… » | f16 |
| « Au rendu, chaque ligne affiche une case à cocher… » | f17 |
| « Tu places un caractère d'échappement devant le symbole : l'antislash `\\`… » | f18 |
| « Toute ponctuation ASCII peut être échappée avec `\\`… » | f19 |
| « L'échappement par `\\` ne fonctionne pas dans le code en ligne ni dans les blocs… » | f20 |
