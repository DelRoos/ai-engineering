# Journal de fabrication — 0.1/indentation

## Plan
- Sujet unique : délimiter des blocs de code en Python avec deux-points (`:`) et l'indentation (4 espaces).
- Fil rouge : boutique de transfert d'argent de Kouadio à Abidjan, puis retrait à Lomé.
- Décision : utiliser `if` de façon minimale comme support visuel d'un bloc, sans anticiper sur `elif`/`else` (vus dans la leçon suivante).

## Rédaction
- Schéma SVG (`assets/indentation-schema.svg`) : montre les niveaux 0, 4, 8 espaces et le retour à 0 (`INDENT` / `DEDENT`).
- Nouveaux termes proposés pour `docs/glossaire.md` : `bloc de code` (B), `indentation` (B), `IndentationError` (A), `TabError` (A).

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Un bloc de code (*code block*) est un ensemble d'instructions... » | f3 |
| « L'en-tête commence par un mot-clé du langage... » | f3 |
| « C'est là qu'intervient l'indentation (*indentation*)... » | f1 |
| « Les espaces ou tabulations au début de chaque ligne logique... » | f1 |
| « Pour suivre ces niveaux, l'analyseur de Python utilise une pile... » | f10 |
| « Si le décalage est identique / augmente / diminue... » | f2 |
| « Ce guide recommande d'utiliser exactement 4 espaces... » | f4 |
| « PEP 8 précise aussi que les espaces sont la méthode privilégiée... » | f5 |
| « Si un fichier mélange des tabulations et des espaces... » | f6 |
| « Avant d'exécuter la moindre ligne du script, il arrête la lecture avec une IndentationError... » | f7 |
| « Si tu as mélangé des tabulations et des espaces de manière incohérente, Python lève une TabError... » | f8 |
