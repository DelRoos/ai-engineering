# Tableau des faits — counter

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Le module de la bibliothèque standard résout ce problème avec **Counter** (un compteur spécialisé pour compter des objets). | `python-collections-doc` | f1 | A Counter is a dict subclass for counting hashable objects. It is a collection where elements are stored as dictionary keys and their counts are stored as dictionary values. | 30% |
| | |  | f5 | Setting a count to zero does not remove an element from a counter. Use del to remove it entirely: | 20% |
| 2 | Un est une sous-classe de qui compte des objets hachables. | `python-collections-doc` | f1 | A Counter is a dict subclass for counting hashable objects. It is a collection where elements are stored as dictionary keys and their counts are stored as dictionary values. | 80% |
| | |  | f6 | As a dict subclass, Counter inherited the capability to remember insertion order. | 40% |
| 3 | Chaque élément devient une clé du dictionnaire, et son nombre d'occurrences devient la valeur associée. | `python-collections-doc` | f8 | Elements are counted from an iterable or added-in from another mapping (or counter). Like dict.update() but adds counts instead of replacing them. Also, the iterable is expected to be a sequence of elements, not a seque… | 33% |
| | |  | f4 | Counter objects have a dictionary interface except that they return a zero count for missing items instead of raising a KeyError: | 22% |
| 4 | En tant que sous-classe de , il conserve aussi l'ordre d'insertion des clés. | `python-collections-doc` | f6 | As a dict subclass, Counter inherited the capability to remember insertion order. | 75% |
| | |  | f1 | A Counter is a dict subclass for counting hashable objects. It is a collection where elements are stored as dictionary keys and their counts are stored as dictionary values. | 38% |
| 5 | En Python, un accepte n'importe quel entier, y compris zéro ou des nombres négatifs. | `python-collections-doc` | f2 | Counts are allowed to be any integer value including zero or negative counts. | 67% |
| | |  | f6 | As a dict subclass, Counter inherited the capability to remember insertion order. | 11% |
| 6 | ### Créer un Counter et lire ses valeurs Tu peux créer un de plusieurs façons selon tes données de départ. | `python-collections-doc` | f1 | A Counter is a dict subclass for counting hashable objects. It is a collection where elements are stored as dictionary keys and their counts are stored as dictionary values. | 20% |
| | |  | f9 | Elements are subtracted from an iterable or from another mapping (or counter). Like dict.update() but subtracts counts instead of replacing them. Both inputs and outputs may be zero or negative. | 20% |
| 7 | La plus courante consiste à lui passer un itérable, comme une liste, un tuple ou une chaîne de caractères. | `python-collections-doc` | f1 | A Counter is a dict subclass for counting hashable objects. It is a collection where elements are stored as dictionary keys and their counts are stored as dictionary values. | 10% |
| | |  | f3 | Elements are counted from an iterable or initialized from another mapping (or counter): | 10% |
| 8 | Tu peux aussi initialiser un à partir d'un dictionnaire existant ou avec des arguments nommés. | `python-collections-doc` | f3 | Elements are counted from an iterable or initialized from another mapping (or counter): | 56% |
| | |  | f4 | Counter objects have a dictionary interface except that they return a zero count for missing items instead of raising a KeyError: | 22% |
| 9 | La grande différence concerne les clés absentes : lire renvoie au lieu de provoquer une . | `python-collections-doc` | f4 | Counter objects have a dictionary interface except that they return a zero count for missing items instead of raising a KeyError: | 22% |
| | |  | f1 | A Counter is a dict subclass for counting hashable objects. It is a collection where elements are stored as dictionary keys and their counts are stored as dictionary values. | 11% |
| 10 | Comme pour tout dictionnaire, les clés doivent être des objets hachables ( , , d'immuables). | `python-collections-doc` | f1 | A Counter is a dict subclass for counting hashable objects. It is a collection where elements are stored as dictionary keys and their counts are stored as dictionary values. | 44% |
| | |  | f2 | Counts are allowed to be any integer value including zero or negative counts. | 11% |
| 11 | La méthode renvoie une liste de tuples triés du plus grand au plus petit. | `python-collections-doc` | f7 | Return a list of the n most common elements and their counts from the most common to the least. If n is omitted or None, most_common() returns all elements in the counter. Elements with equal counts are ordered in the o… | 71% |
| | |  | f11 | Return an iterator over elements repeating each as many times as its count. Elements are returned in the order first encountered. If an element’s count is less than one, elements() will ignore it. | 29% |
| 12 | Si tu ne passes aucun argument, ou si tu passes , elle renvoie tous les éléments classés par fréquence. | `python-collections-doc` | f7 | Return a list of the n most common elements and their counts from the most common to the least. If n is omitted or None, most_common() returns all elements in the counter. Elements with equal counts are ordered in the o… | 38% |
| | |  | f1 | A Counter is a dict subclass for counting hashable objects. It is a collection where elements are stored as dictionary keys and their counts are stored as dictionary values. | 12% |
| 13 | En cas d'égalité entre deux produits, garde l'ordre dans lequel ils ont été rencontrés la première fois. | `python-collections-doc` | f7 | Return a list of the n most common elements and their counts from the most common to the least. If n is omitted or None, most_common() returns all elements in the counter. Elements with equal counts are ordered in the o… | 33% |
| | |  | f6 | As a dict subclass, Counter inherited the capability to remember insertion order. | 8% |
| 14 | Pour connaître le nombre total d'articles comptés, utilise la méthode , disponible depuis Python 3.10. | `python-collections-doc` | f10 | Compute the sum of the counts. | 30% |
| | |  | f6 | As a dict subclass, Counter inherited the capability to remember insertion order. | 20% |
| 15 | À l'inverse, tu peux reconstruire la liste des éléments répétés selon leur compteur avec . | `python-collections-doc` | f7 | Return a list of the n most common elements and their counts from the most common to the least. If n is omitted or None, most_common() returns all elements in the counter. Elements with equal counts are ordered in the o… | 22% |
| | |  | f1 | A Counter is a dict subclass for counting hashable objects. It is a collection where elements are stored as dictionary keys and their counts are stored as dictionary values. | 11% |
| 16 | Il répète chaque clé selon son effectif et ignore les comptes inférieurs à . | `python-collections-doc` | f11 | Return an iterator over elements repeating each as many times as its count. Elements are returned in the order first encountered. If an element’s count is less than one, elements() will ignore it. | 50% |
| | |  | f4 | Counter objects have a dictionary interface except that they return a zero count for missing items instead of raising a KeyError: | 12% |
| 17 | Contrairement à qui remplace l'ancienne valeur, additionne les nouveaux effectifs aux anciens. | `python-collections-doc` | f8 | Elements are counted from an iterable or added-in from another mapping (or counter). Like dict.update() but adds counts instead of replacing them. Also, the iterable is expected to be a sequence of elements, not a seque… | 25% |
| | |  | f1 | A Counter is a dict subclass for counting hashable objects. It is a collection where elements are stored as dictionary keys and their counts are stored as dictionary values. | 12% |
| 18 | Sinon, compte chaque tuple comme un élément. | `python-collections-doc` | f11 | Return an iterator over elements repeating each as many times as its count. Elements are returned in the order first encountered. If an element’s count is less than one, elements() will ignore it. | 33% |
| | |  | f1 | A Counter is a dict subclass for counting hashable objects. It is a collection where elements are stored as dictionary keys and their counts are stored as dictionary values. | 17% |
| 19 | De son côté, soustrait les effectifs et peut produire des valeurs nulles ou négatives. | `python-collections-doc` | f9 | Elements are subtracted from an iterable or from another mapping (or counter). Like dict.update() but subtracts counts instead of replacing them. Both inputs and outputs may be zero or negative. | 88% |
| | |  | f1 | A Counter is a dict subclass for counting hashable objects. It is a collection where elements are stored as dictionary keys and their counts are stored as dictionary values. | 25% |
| 20 | Tu peux aussi traiter deux comme des **multisets** (des ensembles avec répétitions) grâce aux opérateurs mathématiques. | `python-collections-doc` | f12 | Addition and subtraction combine counters by adding or subtracting the counts of corresponding elements. Intersection and union return the minimum and maximum of corresponding counts. | 18% |
| | |  | f1 | A Counter is a dict subclass for counting hashable objects. It is a collection where elements are stored as dictionary keys and their counts are stored as dictionary values. | 9% |
| 21 | L'addition ( ) additionne les effectifs, et la soustraction ( ) les soustrait. | `python-collections-doc` | f9 | Elements are subtracted from an iterable or from another mapping (or counter). Like dict.update() but subtracts counts instead of replacing them. Both inputs and outputs may be zero or negative. | 40% |
| | |  | f1 | A Counter is a dict subclass for counting hashable objects. It is a collection where elements are stored as dictionary keys and their counts are stored as dictionary values. | 20% |
| 22 | L'intersection ( ) prend le minimum de chaque paire, tandis que l'union ( ) prend le maximum. | `python-collections-doc` | f12 | Addition and subtraction combine counters by adding or subtracting the counts of corresponding elements. Intersection and union return the minimum and maximum of corresponding counts. | 25% |
| | |  | f11 | Return an iterator over elements repeating each as many times as its count. Elements are returned in the order first encountered. If an element’s count is less than one, elements() will ignore it. | 12% |
| 23 | Ils suppriment aussi tout résultat inférieur ou égal à zéro. | `python-collections-doc` | f13 | Each operation can accept inputs with signed counts, but the output will exclude results with counts of zero or below. | 29% |
| | |  | f2 | Counts are allowed to be any integer value including zero or negative counts. | 14% |
| 24 | Depuis Python 3.10, tu peux aussi comparer deux avec , , , , et . | `python-collections-doc` | f6 | As a dict subclass, Counter inherited the capability to remember insertion order. | 33% |
| | |  | f14 | All of those tests treat missing elements as having zero counts so that Counter(a=1) == Counter(a=1, b=0) returns true. | 33% |
| 25 | Ces comparaisons traitent toute clé absente comme un effectif égal à . | `python-collections-doc` | f14 | All of those tests treat missing elements as having zero counts so that Counter(a=1) == Counter(a=1, b=0) returns true. | 50% |
| | |  | f4 | Counter objects have a dictionary interface except that they return a zero count for missing items instead of raising a KeyError: | 25% |
| 26 | Si tu écris , la clé reste présente dans le . | `python-collections-doc` | f4 | Counter objects have a dictionary interface except that they return a zero count for missing items instead of raising a KeyError: | 25% |
| | |  | f8 | Elements are counted from an iterable or added-in from another mapping (or counter). Like dict.update() but adds counts instead of replacing them. Also, the iterable is expected to be a sequence of elements, not a seque… | 25% |
| 27 | Pour supprimer complètement une entrée, utilise l'instruction . | `python-collections-doc` | f5 | Setting a count to zero does not remove an element from a counter. Use del to remove it entirely: | 20% |
| | |  | f1 | A Counter is a dict subclass for counting hashable objects. It is a collection where elements are stored as dictionary keys and their counts are stored as dictionary values. | 0% |
| 28 | **Cause :** Quand tu passes une liste à ou à , Python compte chaque élément de la liste. | `python-collections-doc` | f11 | Return an iterator over elements repeating each as many times as its count. Elements are returned in the order first encountered. If an element’s count is less than one, elements() will ignore it. | 25% |
| | |  | f6 | As a dict subclass, Counter inherited the capability to remember insertion order. | 12% |
| 29 | **Cause :** Affecter à une clé met simplement sa valeur à sans la retirer du dictionnaire sous-jacent. | `python-collections-doc` | f8 | Elements are counted from an iterable or added-in from another mapping (or counter). Like dict.update() but adds counts instead of replacing them. Also, the iterable is expected to be a sequence of elements, not a seque… | 30% |
| | |  | f4 | Counter objects have a dictionary interface except that they return a zero count for missing items instead of raising a KeyError: | 20% |
| 30 | Tu peux aussi écrire pour obtenir un nouveau sans valeur nulle ou négative. | `python-collections-doc` | f8 | Elements are counted from an iterable or added-in from another mapping (or counter). Like dict.update() but adds counts instead of replacing them. Also, the iterable is expected to be a sequence of elements, not a seque… | 12% |
| | |  | f1 | A Counter is a dict subclass for counting hashable objects. It is a collection where elements are stored as dictionary keys and their counts are stored as dictionary values. | 0% |

## Termes en gras absents du glossaire

- multisets

## Sorties de commande sans date de relevé

- aucune
