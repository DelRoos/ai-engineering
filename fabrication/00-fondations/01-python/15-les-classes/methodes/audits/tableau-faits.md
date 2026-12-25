# Tableau des faits — methodes

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | En Python, les seules opérations comprises par une instance passent par le point pour accéder à ses membres (les lire ou les modifier). | `python-doc-classes` | f1 | The only operations understood by instance objects are attribute references. There are two kinds of valid attribute names: data attributes and methods. | 36% |
| | |  | f9 | There is no shorthand for referencing data attributes (or other methods!) from within methods. I find that this actually increases the readability of methods: there is no chance of confusing local variables and instance… | 27% |
| 2 | Quand tu écris , est une méthode qui modifie la liste . | `python-ref-datamodel` | f7 | When an instance method object is created by retrieving a user-defined function object from a class via one of its instances, its __self__ attribute is the instance, and the method object is said to be bound. The new me… | 40% |
| | |  | f16 | An example of a built-in method is alist.append(), assuming alist is a list object. In this case, the special read-only attribute __self__ is set to the object denoted by alist. | 20% |
| 3 | En Python, rien ne permet de bloquer l'accès direct aux attributs depuis l'extérieur. | `python-doc-classes` | f14 | In fact, nothing in Python makes it possible to enforce data hiding — it is all based upon convention. | 56% |
| | |  | f9 | There is no shorthand for referencing data attributes (or other methods!) from within methods. I find that this actually increases the readability of methods: there is no chance of confusing local variables and instance… | 33% |
| 4 | Python suit un ordre précis en deux temps. | `python-doc-classes` | f1 | The only operations understood by instance objects are attribute references. There are two kinds of valid attribute names: data attributes and methods. | 17% |
| | |  | f9 | There is no shorthand for referencing data attributes (or other methods!) from within methods. I find that this actually increases the readability of methods: there is no chance of confusing local variables and instance… | 17% |
| 5 | Python insère simplement l'objet en premier, avant les éventuels arguments. | `python-doc-classes` | f6 | In general, calling a method with a list of n arguments is equivalent to calling the corresponding function with an argument list that is created by inserting the method’s instance object before the first argument. | 38% |
| | |  | f4 | the special thing about methods is that the instance object is passed as the first argument of the function. | 25% |
| 6 | Ce nom n'a aucun statut spécial pour Python, mais le respecter rend ton code clair. | `python-doc-classes` | f11 | Often, the first argument of a method is called self. This is nothing more than a convention: the name self has absolutely no special meaning to Python. Note, however, that by not following the convention your code may … | 45% |
| | |  | f9 | There is no shorthand for referencing data attributes (or other methods!) from within methods. I find that this actually increases the readability of methods: there is no chance of confusing local variables and instance… | 18% |
| 7 | Tu dois toujours écrire devant un attribut ou une autre méthode. | `python-doc-classes` | f3 | A method is a function that “belongs to” an object. | 29% |
| | |  | f10 | Methods may call other methods by using method attributes of the self argument: | 29% |
| 8 | Tu n'es même pas obligé d'appeler une méthode tout de suite après l'avoir lue. | `python-doc-classes` | f3 | A method is a function that “belongs to” an object. | 20% |
| | |  | f10 | Methods may call other methods by using method attributes of the self argument: | 20% |
| 9 | Il fabrique ensuite un objet méthode lié qui associe l'instance et cette fonction. | `python-ref-datamodel` | f7 | When an instance method object is created by retrieving a user-defined function object from a class via one of its instances, its __self__ attribute is the instance, and the method object is said to be bound. The new me… | 62% |
| | |  | f16 | An example of a built-in method is alist.append(), assuming alist is a list object. In this case, the special read-only attribute __self__ is set to the object denoted by alist. | 12% |
| 10 | Si un attribut d'instance porte le même nom qu'une méthode, Python s'arrête à l'instance lors de la recherche. | `python-doc-classes` | f11 | Often, the first argument of a method is called self. This is nothing more than a convention: the name self has absolutely no special meaning to Python. Note, however, that by not following the convention your code may … | 33% |
| | |  | f13 | If the same attribute name occurs in both an instance and in a class, then attribute lookup prioritizes the instance: | 33% |
| 11 | Comme Python envoie l'instance en premier argument, la fonction reçoit un argument de trop, ce qui lève une : Python signale que attend 1 argument positionnel, mais en a reçu 2 ( et ). | `python-doc-classes` | f12 | Surely Python raises an exception when a function that requires an argument is called without any — even if the argument isn’t actually used… | 33% |
| | |  | f4 | the special thing about methods is that the instance object is passed as the first argument of the function. | 27% |
| 12 | Pour corriger, ajoute toujours comme premier paramètre : Si un attribut de données porte le même nom qu'une méthode, Python trouve l'attribut d'instance en premier. | `python-doc-classes` | f11 | Often, the first argument of a method is called self. This is nothing more than a convention: the name self has absolutely no special meaning to Python. Note, however, that by not following the convention your code may … | 35% |
| | |  | f9 | There is no shorthand for referencing data attributes (or other methods!) from within methods. I find that this actually increases the readability of methods: there is no chance of confusing local variables and instance… | 24% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
