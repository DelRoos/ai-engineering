# Tableau des faits — init-self

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Par convention, son premier paramètre s'appelle ** **. | `python-doc-classes` | f5 | Often, the first argument of a method is called self. This is nothing more than a convention: the name self has absolutely no special meaning to Python. | 75% |
| | |  | f4 | the special thing about methods is that the instance object is passed as the first argument of the function. | 25% |
| 2 | ### Ce qui se passe quand tu crées un objet Quand tu appelles le nom d'une classe comme une fonction, par exemple , Python effectue une **instanciation** (*instantiation*). | `python-doc-classes-fr` | f12 | Quand une classe définit une méthode __init__(), l'instanciation de la classe appelle automatiquement __init__() pour la nouvelle instance de la classe. | 13% |
| 3 | Il fabrique d'abord un **objet** (*object*) vide en mémoire. | `python-doc-classes` | f1 | The instantiation operation (“calling” a class object) creates an empty object. Many classes like to create objects with instances customized to a specific initial state. Therefore a class may define a special method na… | 67% |
| | |  | f4 | the special thing about methods is that the instance object is passed as the first argument of the function. | 17% |
| 4 | Si la classe définit une méthode nommée , Python l'appelle aussitôt sur ce nouvel objet. | `python-doc-classes` | f1 | The instantiation operation (“calling” a class object) creates an empty object. Many classes like to create objects with instances customized to a specific initial state. Therefore a class may define a special method na… | 33% |
| | |  | f2 | When a class defines an __init__() method, class instantiation automatically invokes __init__() for the newly created class instance. | 33% |
| 5 | Les doubles tirets bas (underscore) de chaque côté signalent une méthode spéciale réservée par Python. | `python-ref-datamodel` | f13 | A class can implement certain operations that are invoked by special syntax (such as arithmetic operations or subscripting and slicing) by defining methods with special names. | 36% |
| | |  | f14 | Called after the instance has been created (by __new__()), but before it is returned to the caller. | 0% |
| 6 | Tous les arguments que tu écris entre les parenthèses de sont transmis directement à . | `python-doc-classes` | f3 | In that case, arguments given to the class instantiation operator are passed on to __init__(). | 43% |
| | |  | f7 | There is no shorthand for referencing data attributes (or other methods!) from within methods. I find that this actually increases the readability of methods: there is no chance of confusing local variables and instance… | 14% |
| 7 | L'**instance** (*instance*) n'est renvoyée à ton programme qu'une fois terminée. | `python-ref-datamodel` | f14 | Called after the instance has been created (by __new__()), but before it is returned to the caller. | 29% |
| | |  | f13 | A class can implement certain operations that are invoked by special syntax (such as arithmetic operations or subscripting and slicing) by defining methods with special names. | 0% |
| 8 | Parce que pour toute méthode d'instance, Python insère automatiquement l'objet concerné tout devant la liste des arguments. | `python-doc-classes` | f4 | the special thing about methods is that the instance object is passed as the first argument of the function. | 23% |
| | |  | f2 | When a class defines an __init__() method, class instantiation automatically invokes __init__() for the newly created class instance. | 15% |
| 9 | L'appel transmet donc l'objet vide en premier, suivi de , puis de . | `python-doc-classes` | f4 | the special thing about methods is that the instance object is passed as the first argument of the function. | 25% |
| | |  | f1 | The instantiation operation (“calling” a class object) creates an empty object. Many classes like to create objects with instances customized to a specific initial state. Therefore a class may define a special method na… | 12% |
| 10 | Le mot n'est pas un mot-clé réservé par le langage Python. | `python-doc-classes` | f5 | Often, the first argument of a method is called self. This is nothing more than a convention: the name self has absolutely no special meaning to Python. | 33% |
| | |  | f4 | the special thing about methods is that the instance object is passed as the first argument of the function. | 17% |
| 11 | Tu pourrais techniquement l'appeler ou , et ton code fonctionnerait quand même. | `python-doc-classes` | f2 | When a class defines an __init__() method, class instantiation automatically invokes __init__() for the newly created class instance. | 14% |
| | |  | f6 | Note, however, that by not following the convention your code may be less readable to other Python programmers, and it is also conceivable that a class browser program might be written that relies upon such a convention. | 14% |
| 12 | En pratique, toute la communauté Python utilise par convention. | `python-doc-classes` | f5 | Often, the first argument of a method is called self. This is nothing more than a convention: the name self has absolutely no special meaning to Python. | 33% |
| | |  | f6 | Note, however, that by not following the convention your code may be less readable to other Python programmers, and it is also conceivable that a class browser program might be written that relies upon such a convention. | 33% |
| 13 | Certains outils d'analyse risquent aussi de s'y perdre. | `python-doc-classes` | f1 | The instantiation operation (“calling” a class object) creates an empty object. Many classes like to create objects with instances customized to a specific initial state. Therefore a class may define a special method na… | 0% |
| | |  | f2 | When a class defines an __init__() method, class instantiation automatically invokes __init__() for the newly created class instance. | 0% |
| 14 | À l'intérieur de , il n'existe aucun raccourci pour désigner les données de l'objet. | `python-doc-classes` | f7 | There is no shorthand for referencing data attributes (or other methods!) from within methods. I find that this actually increases the readability of methods: there is no chance of confusing local variables and instance… | 29% |
| | |  | f4 | the special thing about methods is that the instance object is passed as the first argument of the function. | 14% |
| 15 | Tu dois toujours écrire devant chaque nom d'attribut. | `python-doc-classes` | f9 | Generally speaking, instance variables are for data unique to each instance and class variables are for attributes and methods shared by all instances of the class: | 14% |
| | |  | f1 | The instantiation operation (“calling” a class object) creates an empty object. Many classes like to create objects with instances customized to a specific initial state. Therefore a class may define a special method na… | 0% |
| 16 | Quand tu écris , Python crée l'**attribut** (*attribute*) sur cette instance précise et y range la valeur reçue. | `python-doc-classes` | f2 | When a class defines an __init__() method, class instantiation automatically invokes __init__() for the newly created class instance. | 18% |
| | |  | f4 | the special thing about methods is that the instance object is passed as the first argument of the function. | 18% |
| 17 | Les attributs attachés à appartiennent uniquement à cette instance précise. | `python-doc-classes` | f7 | There is no shorthand for referencing data attributes (or other methods!) from within methods. I find that this actually increases the readability of methods: there is no chance of confusing local variables and instance… | 33% |
| | |  | f8 | Data attributes need not be declared; like local variables, they spring into existence when they are first assigned to. | 33% |
| 18 | Le constructeur ne doit renvoyer aucune valeur autre que . | `python-ref-datamodel` | f15 | no non-None value may be returned by __init__(); doing so will cause a TypeError to be raised at runtime. | 83% |
| | |  | f13 | A class can implement certain operations that are invoked by special syntax (such as arithmetic operations or subscripting and slicing) by defining methods with special names. | 0% |
| 19 | En revanche, écrire à la fin déclenche une lors de l'instanciation. | `python-ref-datamodel` | f13 | A class can implement certain operations that are invoked by special syntax (such as arithmetic operations or subscripting and slicing) by defining methods with special names. | 0% |
| | |  | f14 | Called after the instance has been created (by __new__()), but before it is returned to the caller. | 0% |
| 20 | Une liste ou un dictionnaire en valeur par défaut cache un piège. | `python-doc-controlflow` | f10 | The default values are evaluated at the point of function definition in the defining scope | 67% |
| | |  | f11 | Important warning: The default value is evaluated only once. This makes a difference when the default is a mutable object such as a list, dictionary, or instances of most classes. | 33% |
| 21 | Il le fait quand il lit la définition de . | `python-doc-controlflow` | f10 | The default values are evaluated at the point of function definition in the defining scope | 25% |
| | |  | f11 | Important warning: The default value is evaluated only once. This makes a difference when the default is a mutable object such as a list, dictionary, or instances of most classes. | 0% |
| 22 | Si tu écris et , toutes les instances qui omettent reçoivent exactement la même liste en mémoire. | `python-doc-controlflow` | f10 | The default values are evaluated at the point of function definition in the defining scope | 11% |
| | |  | f11 | Important warning: The default value is evaluated only once. This makes a difference when the default is a mutable object such as a list, dictionary, or instances of most classes. | 11% |
| 23 | Pour éviter ce partage invisible, utilise toujours comme valeur sentinelle dans la signature. | `python-doc-controlflow` | f10 | The default values are evaluated at the point of function definition in the defining scope | 22% |
| | |  | f11 | Important warning: The default value is evaluated only once. This makes a difference when the default is a mutable object such as a list, dictionary, or instances of most classes. | 22% |
| 24 | Puis, à l'intérieur de , crée une nouvelle liste si le paramètre vaut . | `python-doc-controlflow` | f10 | The default values are evaluated at the point of function definition in the defining scope | 29% |
| | |  | f11 | Important warning: The default value is evaluated only once. This makes a difference when the default is a mutable object such as a list, dictionary, or instances of most classes. | 14% |

## Termes en gras absents du glossaire

- `__init__`
- constructeur
- `self`
- instanciation
- instance

## Sorties de commande sans date de relevé

- aucune
