# Journal de production — 0.2/path

## Plan

- **Décisions** :
  - Structurer la leçon en deux temps reliés : d'abord le mécanisme général des variables shell vs variables d'environnement (`export`, `env`, `printenv`), puis son application majeure avec `$PATH` (`which`, `command -v`, `command not found`, ajout dans `~/.bashrc`).
  - Utiliser `bash` exécuté via Git Bash sous Windows (en isolant les exemples dans des scripts reproductibles) tout en précisant le comportement Ubuntu/Linux pour `~/.bashrc` et `command_not_found_handle` à partir des manpages officielles.
- **Écarté** :
  - Les détails avancés sur `declare -x`, `hash -r` en profondeur, ou les différences entre `~/.bash_profile` et `~/.profile` (réservés au chapitre 4 ou hors périmètre pour ne pas dépasser 2 000 mots).
  - La personnalisation avancée de `.bashrc` (`alias`, prompt `PS1`), qui fait l'objet de la notion suivante `alias-config`.
- **Doutes** :
  - Aucun doute sur les faits sourcés (tous vérifiés dans le manuel GNU Bash, Coreutils et les manpages Ubuntu).
  - À noter pour le glossaire : `builtin` (A) et `variable shell` (B) sont nouveaux dans ce chapitre ; `variable d'environnement` (B) et `PATH` (A) existent déjà dans `docs/glossaire.md`.

## Rédaction

- **Décisions** :
  - Chaque phrase est maintenue à 20 mots ou moins pour respecter la règle de lisibilité B1.
  - Les exemples `bash` ont été exécutés sous Git Bash le 23 décembre 2026 ; pour le format Linux de `$PATH` dans l'exemple 2, la provenance (manuel GNU Bash) est explicitement indiquée.
- **Écarté** :
  - Le mot `environnement` n'est pas mis en gras seul afin d'éviter un faux terme hors glossaire.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Quand tu ouvres un terminal, **bash** retient des informations… » | f1 |
| « Lorsqu'un programme démarre, le système lui remet un tableau… » | f1 |
| « Les commandes lancées par Bash héritent de cet environnement. » | f2 |
| « La commande interne `export` marque une variable shell… » | f5 |
| « Tu peux aussi tout faire en une ligne avec `export COOP_VILLE="Kara"`. » | f6 |
| « Si tu modifies une variable déjà exportée… » | f3 |
| « À l'inverse, `export -n COOP_VILLE` la retire de l'environnement… » | f7 |
| « La variable `COOP_VILLE` entre alors dans l'environnement uniquement… » | f4 |
| « Sans argument, `env` affiche tout l'environnement courant. » | f19 |
| « Elle lance aussi un programme avec une variable temporaire… » | f18 |
| « De son côté, `printenv` sans argument affiche toutes les variables… » | f20 |
| « Si tu passes un nom comme `printenv COOP_VILLE`… » | f20 |
| « Elle renvoie le **code de sortie** `0` si la variable existe, et `1` sinon. » | f21 |
| « La variable `$PATH` contient une liste de dossiers séparés par `:`… » | f8 |
| « Sur Ubuntu, sa valeur ressemble souvent à… » | f8 |
| « Quand tu tapes une commande sans slash (`/`)… » | f11 |
| « Pour éviter de relire le disque à chaque appel, Bash garde le chemin… » | f12 |
| « La commande `which` cherche dans `$PATH` l'exécutable… » | f22 |
| « Avec `-a`, `which -a python3` affiche tous les exécutables… » | f23 |
| « Il affiche en un mot le chemin de l'exécutable ou le nom du builtin… » | f15 |
| « Dans les deux cas, `command -v` renvoie `0` si la commande existe… » | f16 |
| « Bash cherche ensuite une fonction spéciale nommée `command_not_found_handle`… » | f13 |
| « Si cette fonction manque, Bash affiche `command not found` et renvoie `127`. » | f14 |
| « La variable `$HOME` contient ton **dossier personnel**… » | f10 |
| « Quand tu ouvres un terminal sous Ubuntu, Bash lit et exécute `~/.bashrc`… » | f17 |
| « Dans Bash, un élément vide dans `$PATH` désigne le dossier courant. » | f9 |
