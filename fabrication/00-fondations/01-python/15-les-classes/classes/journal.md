# Journal de fabrication — `0.1/classes`

## Plan

- **Décisions** : ancrer la leçon sur la gestion d'une épicerie à Dakar (Moussa), où les dictionnaires montrent leurs limites (fautes de frappe silencieuses sur les clés, données séparées des traitements). Limiter strictement le périmètre à la création de classe (`class NomEnCapWords: pass`), l'instanciation (`obj = Classe()`), la distinction classe / instance (analogie du moule à briques à Thiès + schéma SVG), l'ajout simple d'attributs avec le point, et `isinstance(obj, Classe)`. Annoncer `__init__` pour la leçon suivante.
- **Écarté** : `__init__`, `self`, les méthodes d'instance, les attributs de classe et l'héritage (traités dans les leçons suivantes du chapitre 15 et du chapitre 16).
- **Doutes** : aucun doute technique ; toutes les règles proviennent du tutoriel officiel Python (`9. Classes`), de la référence `Built-in functions` (`isinstance`) et de PEP 8 (`CapWords`).

## Rédaction

- **Structure** : problème concret de l'épicerie à Dakar → regroupement données/comportements dans une classe → syntaxe `class` et convention `CapWords` → analogie du moule à briques à Thiès et limites → instanciation et schéma SVG → attributs de données avec le point → 3 exemples progressifs (création de deux instances, calcul de vente avec `isinstance()`, piège des parenthèses oubliées) → 2 erreurs fréquentes → 2 mini-exercices → À retenir.
- **Écarté** : mentionner `type(obj)` en détail pour éviter de disperser l'attention ; `isinstance()` est privilégié comme recommandé par le tutoriel officiel.
- **Doutes** : vérifier le nombre exact de mots de prose et la longueur maximale des phrases via `contenu.py --executer`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Une classe sert à rassembler dans un même endroit des données et des fonctionnalités liées. » | f1 |
| « Quand tu définis une classe, tu crées en réalité un nouveau type d'objet en Python. » | f1 |
| « Chaque objet fabriqué à partir de cette classe porte ses propres attributs pour retenir son état. » | f2 |
| « Plus tard, il pourra aussi porter des méthodes, c'est-à-dire des fonctions attachées à l'objet… » | f2 |
| « Comme une fonction définie avec def, une définition de classe doit être exécutée par Python… » | f3 |
| « Quand Python finit de lire le bloc class, il fabrique un objet classe en mémoire… » | f4 |
| « La norme officielle CapWords demande de commencer chaque mot du nom d'une classe… » | f11 |
| « En Python, une classe minimale comme class Product: pass fabrique d'abord un objet vide. » | f6 |
| « En Python, on écrit le nom de la classe suivi de parenthèses, exactement comme un appel de fonction… » | f5 |
| « Quand tu écris milk = Product(), Python appelle l'objet classe Product et crée une nouvelle instance vide… » | f5, f6 |
| « Les opérations possibles sur une instance passent par des références d'attributs, écrites avec un point… » | f7 |
| « En Python, tu n'as pas besoin de déclarer les attributs de données à l'avance dans la classe. » | f8 |
| « Comme une variable ordinaire, un attribut apparaît sur l'instance au moment même où tu lui affectes… » | f8 |
| « Python fournit la fonction intégrée isinstance(objet, Classe) pour vérifier le type d'une instance. » | f9 |
| « Elle renvoie True si l'objet est bien une instance de la classe demandée, ou d'une classe qui en hérite… » | f10 |
