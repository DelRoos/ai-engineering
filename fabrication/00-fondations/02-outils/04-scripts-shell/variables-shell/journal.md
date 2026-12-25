# Journal — `0.2/variables-shell`

## Plan

- **Décisions** : Traiter les six notions dans l'ordre logique d'utilisation : affectation sans espace, expansion et word splitting (`"$NOM"`), guillemets simples vs doubles, substitution de commande `$(...)`, paramètres positionnels (`$0`, `$1`, `$2`, `$#`, `"$@"`), et saisie avec `read -r`.
- **Analogie retenue** : Le bordereau de livraison de la coopérative de Kara avec une pochette plastique (guillemets doubles) pour empêcher les mots avec espaces de se séparer.
- **Écarté** : Les tableaux bash (`declare -a`) et les manipulations avancées de chaînes (`${VAR%%...}`), hors périmètre du module 0.2.
- **Doutes** : Aucun doute bloquant ; toutes les affirmations proviennent du manuel officiel GNU Bash.

## Rédaction

- **Structure** : Respecte `plan.yaml`, 3 exemples exécutables en bash (sorties relevées le 23 décembre 2026 via Git Bash), 2 erreurs fréquentes, 2 mini-exercices, schéma SVG `assets/variables-shell-schema.svg`.
- **Écarté** : Exemple interactif bloquant sur `read -p` sans entrée ; remplacé par un flux `printf ... | { read -r ... }` pour que l'exemple soit exécutable tel quel tout en expliquant `-p` dans le cours.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Une variable shell est un paramètre associé… » | f1 |
| « Pour lui donner une valeur, tu écris le nom… » | f2 |
| « Attention à la règle d'or en bash : ne mets aucun espace… » | f2 |
| « Si tu laisses la droite du signe = vide… » | f2, f3 |
| « Pour lire la valeur enregistrée dans NOM… » | f4 |
| « Ce remplacement s'appelle une expansion de paramètre… » | f4 |
| « Entoure alors le nom d'accolades… » | f5 |
| « Si tu écris $VILLE sans guillemets, bash applique le word splitting… » | f6 |
| « Par défaut, $IFS contient l'espace… » | f7 |
| « Pour bloquer ce découpage, entoure toujours tes variables de guillemets doubles… » | f10 |
| « Les guillemets simples ('...') figent tout le texte… » | f8 |
| « Tu ne peux même pas mettre un autre guillemet simple… » | f8 |
| « Les guillemets doubles ("...") protègent les espaces… » | f9, f10 |
| « La substitution de commande exécute une commande dans un sous-shell… » | f11 |
| « Entoure "$(...)" de guillemets doubles… » | f12 |
| « Bash range automatiquement ces valeurs dans des paramètres positionnels… » | f13 |
| « $0 contient le nom du script… » | f15 |
| « À partir du dixième argument, les accolades deviennent obligatoires… » | f14 |
| « $# donne le nombre total d'arguments… » | f16 |
| « "$@" développe tous les arguments reçus un par un… » | f17 |
| « La commande interne read lit une ligne depuis stdin… » | f18 |
| « L'option -p affiche le message d'invite… » | f19 |
| « L'option -r empêche le caractère \… » | f20 |
