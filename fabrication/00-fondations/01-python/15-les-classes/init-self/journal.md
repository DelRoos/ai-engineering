# Journal de production — `0.1/init-self`

## Recherche

- **Pages lues** avec `outils/production/lire_page.py` :
  - `https://docs.python.org/3/tutorial/classes.html` (sections 9.3.2 à 9.4)
  - `https://docs.python.org/fr/3/tutorial/classes.html` (sections 9.3.2 à 9.3.5)
  - `https://docs.python.org/3/tutorial/controlflow.html` (section 4.9.1)
  - `https://docs.python.org/3/reference/datamodel.html` (sections 3.3 et 3.3.1)
- **Décisions** : centrer la leçon sur `__init__`, le passage implicite de `self` et la convention associée, la création d'attributs d'instance, les valeurs par défaut (avec le piège des mutables `[]` et la solution `None`), et la validation des entrées avec `raise ValueError(...)`.
- **Écarté** : les méthodes d'instance ordinaires (leçon `methodes`), les variables de classe (leçon `variables-classe`), `__new__`, `__str__` et `__eq__` (leçon `methodes-speciales`), et `@dataclass` (leçon `dataclasses`).

## Plan

- **Fil rouge** : Fatou au marché Sandaga (Dakar) pour les lots de beignets et bocaux d'épices, complété par Mariam à Bobo-Dioulasso pour les caisses de karité et Aminata/Koffi à Abidjan.
- **Mécanisme** :
  1. Instanciation : création d'un objet vide puis appel automatique de `__init__` avec les arguments de la classe.
  2. Passage implicite de `self` en premier argument ; `self` est une convention (non un mot-clé) et reste obligatoire pour lire/écrire les attributs d'instance.
  3. Indépendance des données entre instances (`morning_lot` vs `evening_lot`).
  4. Valeurs par défaut dans `__init__` et piège du mutable default (`[]` évalué une seule fois à la définition) résolu avec `None`.
  5. Validation des arguments dès `__init__` avec `raise ValueError(...)` avant d'attacher les attributs.
- **Doutes** : aucun.

## Rédaction

- **Décisions** :
  - Analogie : fiche d'arrivée au port de Lomé, avec sa limite (le papier accepte un oubli ou un poids négatif, alors que `__init__` + `raise ValueError` bloque l'objet).
  - Deux erreurs fréquentes : oubli de `self` (`TypeError: ... takes 2 positional arguments but 3 were given`) et `items=[]` partagé entre instances.
  - Deux mini-exercices : écriture de `SpiceJar` (validation + valeur par défaut) et diagnostic/correction d'un bug `items=[]`.
- **Écarté** : mention d'assistants de code IA (interdit à l'étape 0).
- **Doutes** : aucun.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « En Python, ce rôle revient à la méthode spéciale `__init__`... » | f1, f2 |
| « Par convention, son premier paramètre s'appelle `self`. » | f5 |
| « Quand tu appelles le nom d'une classe comme une fonction... » | f1, f12 |
| « Il fabrique d'abord un objet vide en mémoire... » | f1 |
| « Si la classe définit une méthode nommée `__init__`, Python l'appelle aussitôt... » | f2 |
| « Les doubles tirets bas (underscore) de chaque côté signalent une méthode spéciale... » | f13 |
| « Tous les arguments que tu écris entre les parenthèses... sont transmis directement à `__init__` » | f3 |
| « L'instance n'est renvoyée à ton programme qu'une fois `__init__` terminée. » | f14 |
| « Le constructeur ne doit renvoyer aucune valeur autre que `None`. » | f15 |
| « En revanche, écrire `return self` à la fin déclenche une `TypeError` lors de l'instanciation. » | f15 |
| « Parce que pour toute méthode d'instance, Python insère automatiquement l'objet concerné tout devant... » | f4 |
| « L'appel `Product("Bissap", 500)` transmet donc l'objet vide en premier... » | f3, f4 |
| « Le mot `self` n'est pas un mot-clé réservé par le langage Python. » | f5 |
| « Changer ce nom rendrait ton code difficile à lire... » | f6 |
| « À l'intérieur de `__init__`, il n'existe aucun raccourci pour désigner les données de l'objet. » | f7 |
| « Quand tu écris `self.name = name`, Python crée l'attribut `name` sur cette instance... » | f8 |
| « Les attributs attachés à `self` appartiennent uniquement à cette instance précise. » | f9 |
| « En Python, la valeur par défaut d'un paramètre est évaluée une seule fois... » | f10 |
| « Si tu écris `def __init__(self, name, tags=[]):` ... toutes les instances qui omettent `tags` reçoivent exactement la même liste... » | f10 |
| « Pour éviter ce partage invisible, utilise toujours `None` comme valeur sentinelle... » | f11 |
| « Puis, à l'intérieur de `__init__`, crée une nouvelle liste si le paramètre vaut `None`. » | f11 |
