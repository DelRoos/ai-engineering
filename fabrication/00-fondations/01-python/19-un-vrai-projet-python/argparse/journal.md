# Journal de production — `0.1/argparse`

## Recherche

- **Sources lues** : documentation officielle de référence (`library/argparse.html`) et tutoriel officiel (`howto/argparse.html`) via `lire_page.py`.
- **Faits extraits** : 25 faits (`f1` à `f24` + `f14b`) couvrant `ArgumentParser`, `add_argument()`, `description=`, `format_help()`, distinction positionnel vs option (`-`/`--`), syntaxe `=`, `dest` (remplacement de `-` par `_`), `type=`, `default=`, `action="store_true"`, `parse_args(argv)`, `Namespace`, `--help` automatique et le piège `type=bool`.
- **Doutes** : aucun. Les sorties des exemples Python sont vérifiées en direct par `contenu.py --executer`.

## Plan

- **Décisions** :
  - Continuer le fil rouge de Fatou et Ibrahima à Sandaga (outil `resume.py` / `caisse_tool.py`).
  - Structurer le mécanisme autour des 4 étapes du schéma (`argv` -> `ArgumentParser` -> conversion/défaut -> `Namespace`) avec la branche `--help / erreur`.
  - Mettre l'accent sur `parse_args(argv)` avec `argv: list[str] | None = None` dès le premier exemple, car c'est indispensable pour les tests automatisés du chapitre 19 et des projets.
- **Écarté** :
  - Les sous-commandes (`add_subparsers`), groupes mutuellement exclusifs et `nargs` avancés : hors périmètre pour une première leçon sur `argparse`.
  - `eval()` : jamais utilisé (règle de la formation).
- **Doutes** :
  - Aucun.

## Rédaction

- **Décisions** :
  - Analogie de la fiche de commande dans un restaurant de Dakar, avec sa limite explicite (forme/type vs logique métier).
  - Deux exemples exécutables : le script de caisse de Sandaga (`parse_cli`) et un outil réutilisable (`build_parser` + `main` + `format_help()`).
  - Deux erreurs fréquentes : `type=bool` vs `action="store_true"`, et `parse_args()` sans paramètre `argv`.
  - Deux mini-exercices pratiques qui font écrire et tester un analyseur.
- **Corrections après relecture experte** :
  - Correction du bloquant sur `action="store_true"` (ne consomme pas de valeur associée, contrairement à une option avec valeur).
  - Ajout des faits `f14b` et `f20`–`f24` dans `sources.yaml` pour sourcer `description=`, `--limit=5000`, `format_help()`, `--limit` sans valeur et `dest` de l'option longue.
  - Correction du schéma (`viewBox="0 0 360 310"`, `args.filename`, élargissement de la boîte `--help / erreur`).
  - Alignement terminologique (`**flag** (drapeau)`, articles hors du gras, `(*positional argument*)`).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Python propose le module argparse (analyseur d'arguments) pour régler ce problème. » | f1 |
| « Le module argparse automatise tout ce travail. » | f1 |
| « Ensuite, argparse lit les chaînes de sys.argv… » | f1 |
| « Il fabrique aussi une page d'aide complète quand l'utilisateur tape -h ou --help. » | f14, f14b |
| « En usage normal, argparse lit sys.argv automatiquement. » | f12 |
| « En test, tu peux lui donner directement ta propre liste de chaînes. » | f13 |
| « À l'étape 2, tu crées un objet ArgumentParser… » | f2 |
| « Tu lui passes souvent une description courte pour expliquer ce que fait le programme. » | f21 |
| « Cet objet ajoute aussi tout seul les options -h et --help… » | f14, f14b |
| « Tu déclares ensuite chaque entrée attendue avec la méthode add_argument(). » | f3 |
| « Le module distingue deux familles selon le préfixe du nom : » | f4 |
| « Il est obligatoire par défaut, et le programme connaît son rôle grâce à sa place… » | f17 |
| « Elle est facultative par défaut, et son ordre… n'a pas d'importance. » | f4, f19 |
| « Sur la ligne de commande, l'utilisateur peut écrire --limit 5000… ou --limit=5000… » | f22 |
| « Cela arrive s'il oublie un argument positionnel, tape une option inconnue… » | f16 |
| « Le module affiche alors le message d'erreur et le résumé d'usage… » | f16 |
| « Par défaut, toute valeur lue sur la ligne de commande arrive sous forme de texte (str). » | f7 |
| « Avec type=int ou type=float, argparse convertit la chaîne pour toi. » | f7 |
| « Si la conversion lève ValueError, TypeError ou ArgumentTypeError… » | f8 |
| « Quand une option avec valeur est absente, son résultat vaut None par défaut. » | f18 |
| « Le paramètre default= permet de choisir une autre valeur de secours… » | f9 |
| « Si tu combines type= et default=, argparse ne convertit default que s'il s'agit d'une chaîne. » | f10 |
| « Pour un interrupteur qui active ou désactive un mode, tu utilises action="store_true". » | f6 |
| « Si le flag est présent, l'attribut vaut True ; s'il est absent, il vaut False. » | f6 |
| « À l'étape 4, la méthode parse_args() renvoie un objet Namespace… » | f11 |
| « Si tu as déclaré -l et --limit, argparse choisit le nom de l'option longue… » | f24 |
| « Si une option longue contient un tiret, comme --min-sales… » | f5 |
| « Tu passes ensuite argv directement à parse_args(argv). » | f13 |
| « En production, quand tu lances python3 resume.py depuis Ubuntu sous WSL… » | règle de la formation |
| « La méthode parse_args(None) lit alors automatiquement sys.argv. » | f12 |
| « En test, tu passes une liste comme ["ventes.csv"] sans le nom du script… » | f13 |
| « Si l'utilisateur tape --limit tout seul sans nombre derrière, parse_args() s'arrête… » | f16, f23 |
| « À l'inverse, un flag action="store_true" ne consomme pas de valeur… » | f16 |
| « Tu peux aussi vérifier le contenu de l'aide générée… grâce à parser.format_help(). » | f20 |
| « Cause : en Python, la fonction bool() renvoie True pour toute chaîne non vide… » | f15 |
| « Cause : sans argument, parse_args() lit toujours sys.argv. » | f12 |
