# Journal de production — `0.2/fonctions-shell`

## Plan

- **Décisions** : centrer la leçon sur la déclaration `nom() { ... }`, les arguments positionnels (`$1`, `$2`, `$#`), la portée locale avec `local`, et la distinction fondamentale entre `return` (code de sortie `0-255`) et `echo` + `$(...)` (renvoi de texte), appliqués à la structuration du script de sauvegarde et de build de la coopérative de karité de Kara.
- **Écarté** : les options avancées de `declare` (`-g`, `-n`), la récursivité et `FUNCNEST`, `trap ... RETURN`, et la forme `${ command; }` de bash 5.3, hors périmètre pour un débutant en module 0.2.
- **Doutes** : aucun bloc Python dans cette leçon (scripts `bash` uniquement). Toutes les sorties ont été exécutées et relevées sous Git Bash le 23 décembre 2026.

## Rédaction

- **Structure** : Problème (duplication dans le script de Kara) -> Déclaration et appel -> Arguments `$1`, `$2`, `$#` -> Portée et `local` -> `return` (`0-255`) -> `echo` et `$(...)` + `<Attention>` sur le sous-shell et `stderr` -> Analogie de l'atelier de Kara -> Schéma SVG (`assets/fonctions-shell-schema.svg`) -> 3 exemples progressifs -> 2 erreurs fréquentes -> 2 mini-exercices -> À retenir.
- **Nouveaux termes proposés pour `docs/glossaire.md`** : `local` (catégorie A), `substitution de commande` (catégorie B), `paramètre positionnel` (catégorie B).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Une fonction regroupe plusieurs commandes pour les exécuter plus tard en tapant simplement son nom » | f3 |
| « Elle s'exécute dans le shell en cours, sans lancer un nouveau processus » | f3 |
| « La syntaxe standard s'écrit avec le nom suivi de parenthèses vides et d'accolades » | f1 |
| « Le mot-clé `function` devant le nom reste facultatif » | f1 |
| « D'abord, laisse un espace ou un retour à la ligne juste après `{` et juste avant `}` » | f1 |
| « Ensuite, termine la dernière commande du bloc par un retour à la ligne ou un point-virgule » | f2 |
| « Pendant l'exécution de la fonction, bash place ces valeurs dans les **paramètres positionnels** » | f4 |
| « Le paramètre spécial `$#` indique le nombre d'arguments reçus par la fonction » | f4 |
| « Au-delà de neuf arguments, entoure le numéro d'accolades, comme `${10}` » | f18 |
| « Une fois la fonction terminée, bash restaure automatiquement les valeurs de `$1`, `$2` et `$#` du script principal » | f5 |
| « En revanche, `$0` garde toujours le nom du script, pas celui de la fonction » | f4 |
| « Si une fonction crée ou modifie une variable, ce changement reste actif dans tout le script après son appel » | f6 |
| « Pour éviter ce piège, déclare tes variables internes avec le mot-clé **local** » | f7 |
| « Ce mot-clé ne s'utilise qu'à l'intérieur d'une fonction ; l'écrire dehors provoque une erreur » | f10 |
| « Une variable déclarée avec `local` n'existe que dans cette fonction et dans les sous-fonctions qu'elle appelle » | f10 |
| « Si une variable globale porte déjà le même nom, la variable `local` la masque temporairement » | f7 |
| « Dès que la fonction se termine, la variable globale retrouve sa valeur d'origine intacte » | f7 |
| « L'instruction `return` arrête immédiatement la fonction et rend la main au script juste après l'appel » | f9 |
| « Sans `return` explicite, la fonction renvoie le statut de la dernière commande qu'elle a exécutée » | f8 |
| « Il accepte uniquement un entier entre `0` et `255` » | f13, f12 |
| « Si tu lui passes un nombre plus grand, bash ne garde que ses 8 bits de poids faible » | f12 |
| « En shell, `0` signifie toujours un succès, et tout nombre de `1` à `255` signale une erreur » | f14 |
| « Tu le récupères aussitôt dans la variable spéciale `$?` » | f15 |
| « Bash exécute l'expression placée dans `$(...)` dans un sous-shell, récupère tout ce qui sort sur `stdout` et supprime les retours à la ligne à la fin » | f16 |
| « Sinon, bash découpe le texte aux espaces et peut interpréter des caractères spéciaux » | f17 |
