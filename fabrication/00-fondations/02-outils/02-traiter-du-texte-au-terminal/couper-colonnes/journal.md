# Journal de fabrication — `0.2/couper-colonnes`

## Plan

- **Décisions** : suivre `plan.yaml` existant. Couvrir `-f`, `-d`, `-s`, les listes (`2,4`) et plages (`1-3`, `-3`, `2-`), `--complement`, `--output-delimiter`, `-c`, ainsi que les deux limites majeures (séparateurs multiples et guillemets CSV).
- **Écarté** : `-b` (octets) et `-z` (fin de ligne NUL) sont seulement mentionnés ou écartés pour garder la leçon centrée sur le texte courant.
- **Doutes** : aucun ; toutes les sorties ont été exécutées et relevées dans Git Bash le 23 décembre 2026.

## Rédaction

- **Décisions** : fil rouge de la coopérative de karité de Kara (Koffi et Aïcha à Lomé) avec `commandes.tsv`, `commandes.csv` et `sync.log`. Schéma SVG en 6 blocs contrastés sur fond clair/sombre.
- **Écarté** : aucune autre commande de traitement (comme `tr` ou `awk`) n'est détaillée ici, seulement mentionnée en perspective pour les erreurs/limites.
- **Doutes** : aucun.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « La commande `cut` lit chaque ligne d'un ou plusieurs fichiers, l'une après l'autre. » | f1 |
| « Elle écrit les parties sélectionnées sur la sortie standard (**stdout**). » | f1 |
| « Si tu ne donnes aucun nom de fichier, ou si tu passes `-`, `cut` lit l'entrée standard (**stdin**). » | f2 |
| « Pour découper une ligne, `cut` propose trois modes : `-b` pour les octets, `-c` pour les caractères et `-f` pour les champs. » | f7 |
| « Tu dois choisir un seul de ces trois modes à chaque appel. » | f7 |
| « Par défaut, `cut` considère que ce délimiteur est la tabulation. » | f3, f11 |
| « Tu dois alors préciser ce séparateur avec l'option `-d` (pour *delimiter*). » | f3 |
| « L'option `-d` n'accepte qu'un seul caractère. » | f11 |
| « Par défaut, l'option `-f` affiche cette ligne en entier sans la modifier. » | f4 |
| « Pour les masquer, ajoute l'option `-s` (pour *only-delimited*). » | f5 |
| « Elle supprime de la sortie toutes les lignes qui ne contiennent pas le délimiteur. » | f5 |
| « Les champs, les caractères et les octets sont toujours numérotés à partir de `1`, jamais à partir de `0`. » | f14 |
| « Pour sélectionner plusieurs morceaux, tu sépares leurs numéros par une virgule, comme `-f 2,4`. » | f14 |
| « Tu peux aussi demander une **plage** (*range*) continue : `N-M`, `-M`, `N-`. » | f14 |
| « Si tu demandes un numéro de colonne qui n'existe pas sur une ligne, `cut` ne déclenche aucune erreur. » | f13 |
| « `cut` écrit toujours les morceaux dans l'ordre d'origine de la ligne, et une seule fois chacun. » | f8 |
| « L'option `--complement` inverse ta sélection : elle affiche tout sauf les champs ou caractères demandés. » | f10 |
| « L'option `--output-delimiter` remplace le séparateur d'entrée dans le résultat affiché... » | f9 |
| « Dans ce cas, utilise l'option `-c` (pour *characters*). » | f6 |
| « `cut` découpe à chaque occurrence du caractère délimiteur, sans jamais les regrouper. » | f12 |
| « Selon la norme RFC 4180, un champ CSV qui contient une virgule doit être entouré de guillemets doubles. » | f15 |
