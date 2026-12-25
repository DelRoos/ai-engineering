# Journal de fabrication — 0.2/conditions-shell

## Plan

- **Décisions** : Structurer la leçon autour du fil rouge (vérification des fiches Markdown de la coopérative de karité de Kara avant mise en ligne). Commencer par le mécanisme du code de retour (`0` = vrai), puis `if/elif/else/fi`, ensuite `[ ... ]` vs `[[ ... ]]`, puis les opérateurs (fichiers, chaînes, nombres), et enfin les boucles `for` et `while`.
- **Écarté** : `case ... esac`, `select`, `until`, et les boucles `for ((i=0; ...))` de style C, hors périmètre des notions demandées.
- **Doutes** : Aucun doute factuel ; tous les comportements ont été vérifiés dans le manuel officiel GNU Bash et testés sous Git Bash le 23 décembre 2026.

## Rédaction

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Bash exécute d'abord la commande placée après if… » | f1, f2 |
| « Sinon, bash teste chaque elif… » | f3 |
| « Si tous les tests échouent, le bloc else… » | f4 |
| « Le mot-clé fi (if à l'envers) ferme toujours… » | f1 |
| « Chaque point-virgule ; avant then peut être remplacé… » | f21 |
| « La syntaxe [ ... ] est un autre nom de la commande interne test. » | f9 |
| « Comme [ est une commande à part entière… » | f9 |
| « De plus, le dernier argument doit obligatoirement être ]. » | f10 |
| « En bash, la construction [[ ... ]] est une version plus moderne… » | f5 |
| « Entre [[ et ]], bash ne découpe pas les variables… » | f6 |
| « De plus, [[ ... ]] te permet de combiner plusieurs tests… » | f8 |
| « -e chemin : vrai si l'élément existe… » | f12 |
| « -f chemin : vrai si l'élément existe et est un fichier régulier… » | f13 |
| « -d chemin : vrai si l'élément existe et est un dossier. » | f11 |
| « -s chemin : vrai si le fichier existe et a une taille… » | sources.yaml / Bash Conditional Expressions |
| « Pour les chaînes de caractères, utilise = (ou == dans [[ ... ]])… » | f14, f15 |
| « Le test -z "$var" est vrai si la chaîne est vide… » | f17 |
| « Dans [[ ... ]], si tu laisses des jokers sans guillemets… » | f7 |
| « Pour les nombres entiers, bash utilise des opérateurs… » | f16 |
| « Les opérateurs -eq, -gt et -lt forcent une comparaison arithmétique… » | f16 |
| « La boucle for parcourt une liste de mots déjà connue… » | f18 |
| « Bash déploie d'abord la liste après in… » | f19 |
| « La boucle while sert quand tu ne connais pas à l'avance… » | f20 |
| « Dans les deux boucles, break permet de sortir… » | f22 |
| « Cause : [ est une commande qui attend ] comme dernier argument… » | f10 |
| « Cause : Les opérateurs =, !=, < et > comparent des chaînes… » | f14, f15 |
| « Correction : Utilise toujours les opérateurs arithmétiques… » | f16 |
