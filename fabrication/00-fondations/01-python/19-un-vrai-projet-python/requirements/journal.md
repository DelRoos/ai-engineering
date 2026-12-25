# Journal de fabrication — `0.1/requirements`

## Plan

- **Décisions** : ancrer la leçon au Togo (Kafui à Lomé et Kodjo à Kara, outil de marge de coopérative de maïs en FCFA). Couvrir : format `requirements.txt` (UTF-8, `#`, `-r`), `pip freeze`, `pip install -r requirements.txt`, spécificateurs `==`, `>=`, `~=` (et virgule), distinction `requirements.txt` vs `pyproject.toml` (`[project].dependencies`), et reproductibilité sur un autre PC.
- **Écarté** : les options avancées de hachage (`--hash`, `--require-hashes`), les fichiers de contraintes (`-c constraints.txt`) et le mode éditable (`-e`), hors portée du niveau d'introduction du module 0.1.
- **Doutes** : aucun doute technique ; tous les faits s'appuient sur les documentations officielles `pip.pypa.io` et `packaging.python.org`.

## Rédaction

- **Structure** : problème de Kafui et Kodjo → pourquoi ne pas partager `.venv` + analogie de la liste de courses → schéma SVG → format `requirements.txt` → `pip freeze` → Exemple 1 (analyse Python d'un `requirements.txt`) → spécificateurs `==`, `>=`, `~=` → Exemple 2 (filtrage des versions en Python) → réinstallation sur un autre PC (`pip install -r`) → `requirements.txt` vs `pyproject.toml` → 2 `<Erreur>` → 2 `<MiniExercice>` → À retenir.
- **Écarté** : exécution réelle de `pip freeze` dans le code Python de la leçon (les commandes terminal sont présentées en blocs `bash`).
- **Doutes** : vérifier le nombre de mots de prose (1 200 à 2 000 mots), la longueur des phrases (<= 20 mots) et les sorties exactes avec `contenu.py --executer`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « À la place, les développeurs partagent une simple recette en texte : le fichier requirements.txt… » | f1 |
| « Un fichier requirements.txt est un fichier texte ordinaire qui rassemble les arguments à passer à pip install. » | f1, f13 |
| « Le nom requirements.txt est une convention très répandue, même si pip accepte n'importe quel autre nom de fichier. » | f1 |
| « Par défaut, pip lit ce fichier avec l'encodage UTF-8. » | f2 |
| « Toute ligne qui commence par # est ignorée par pip. » | f3 |
| « Un espace suivi de # en milieu de ligne transforme aussi le reste de la ligne en commentaire. » | f3 |
| « Un fichier requirements.txt peut même inclure un autre fichier de dépendances grâce à l'option -r… » | f4 |
| « La commande pip freeze affiche tous les packages installés dans l'environnement actif, déjà mis en forme pour requirements.txt. » | f5 |
| « Sur Windows natif, tu peux utiliser py -m pip freeze > requirements.txt. » | f5 |
| « La commande trie les packages par ordre alphabétique sans tenir compte des majuscules. » | f5 |
| « Il fige aussi toutes leurs dépendances transitives… » | f17 |
| « Par défaut, pip freeze exclut les outils de base qui servent à gérer les paquets eux-mêmes. » | f6 |
| « Sur Python 3.12 et plus récent, seul pip est omis, alors que sur Python 3.11 et antérieur, pip, setuptools, wheel et distribute sont exclus. » | f6 |
| « Si tu veux une capture complète qui inclut ces outils, ajoute l'option --all. » | f6 |
| « Retiens enfin que pip freeze décrit uniquement l'état installé à l'instant T, sans résoudre de conflits comme un fichier verrou (lockfile). » | f7 |
| « Quand tu installes un package sans précision de version, pip télécharge la version stable la plus récente disponible. » | f19 |
| « == (égalité stricte) : impose exactement la version demandée… » | f10 |
| « Cette pratique s'appelle le pinning (épinglage de version). » | f18 |
| « Elle protège ton application contre les bugs ou incompatibilités d'une mise à jour imprévue. » | f16 |
| « >= (version minimale) : accepte la version indiquée ou n'importe quelle version plus récente… » | f11 |
| « ~= (version compatible) : autorise les mises à jour correctives sans changer de branche majeure ou mineure. » | f11 |
| « Écrire ~=2.2 équivaut à >=2.2, ==2.*… » | f11 |
| « Écrire ~=1.4.5 équivaut à >=1.4.5, ==1.4.*… » | f11 |
| « La virgule agit comme un ET logique : la version installée doit respecter toutes les clauses à la fois. » | f12 |
| « Attention : l'opérateur ~= ne doit jamais s'utiliser avec un seul chiffre comme ~=1… » | f11 |
| « Il installe toutes les dépendances listées dans le fichier en une seule commande : python3 -m pip install -r requirements.txt » | f8 |
| « Sous Windows natif, la commande devient py -m pip install -r requirements.txt. » | f8 |
| « Le drapeau -r dit à pip de lire les packages dans le fichier indiqué… » | f1 |
| « Si le requirements.txt a été produit avec pip freeze, Kodjo obtient les mêmes versions exactes que Kafui, y compris pour les dépendances transitives. » | f17 |
| « La table [project] de pyproject.toml permet aussi de lister les dépendances d'un package dans dependencies. » | f15 |
| « Le fichier pyproject.toml décrit les besoins minimaux et souples d'un package réutilisable… » | f13, f14 |
| « On y met généralement des plages larges comme >= ou ~= pour éviter de bloquer un utilisateur… » | f14 |
| « Quand quelqu'un installe ton package avec pip, pip lit automatiquement pyproject.toml, jamais requirements.txt. » | f9 |
| « À l'inverse, requirements.txt sert souvent à décrire un environnement complet prêt à être déployé ou partagé pour une application. » | f13 |
| « On y fige toutes les versions avec == pour obtenir exactement les mêmes installations d'un PC à l'autre. » | f14, f18 |
| « Selon la spécification officielle, l'opérateur ~= interdit les numéros de version à un seul segment comme ~=1. » | f11 |
