# Tableau des faits — variables-classe

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Une **variable d'instance** (*instance variable*) stocke une donnée propre à un seul objet. | `python-doc-classes` | f8 | Correct design of the class should use an instance variable instead: | 50% |
| | |  | f1 | Generally speaking, instance variables are for data unique to each instance and class variables are for attributes and methods shared by all instances of the class: | 25% |
| 2 | Une **variable de classe** (*class variable*) stocke une donnée partagée par toutes les instances. | `python-doc-classes` | f7 | For example, the tricks list in the following code should not be used as a class variable because just a single list would be shared by all Dog instances: | 62% |
| | |  | f1 | Generally speaking, instance variables are for data unique to each instance and class variables are for attributes and methods shared by all instances of the class: | 50% |
| 3 | Toute variable écrite directement dans ce bloc entre dans l'espace de nommage de la classe. | `python-doc-classes` | f2 | Valid attribute names are all the names that were in the class’s namespace when the class object was created. | 33% |
| | |  | f7 | For example, the tricks list in the following code should not be used as a class variable because just a single list would be shared by all Dog instances: | 22% |
| 4 | Il regarde d'abord si existe sur l'instance elle-même. | `python-doc-classes` | f5 | If the same attribute name occurs in both an instance and in a class, then attribute lookup prioritizes the instance: | 60% |
| | |  | f9 | Objects have individuality, and multiple names (in multiple scopes) can be bound to the same object. This is known as aliasing in other languages. | 20% |
| 5 | Python lit alors dans l'espace de nommage de la classe. | `python-doc-classes` | f2 | Valid attribute names are all the names that were in the class’s namespace when the class object was created. | 50% |
| | |  | f1 | Generally speaking, instance variables are for data unique to each instance and class variables are for attributes and methods shared by all instances of the class: | 17% |
| 6 | Pour changer la valeur commune à tous les objets, modifie la variable sur la classe. | `python-doc-classes` | f3 | Class attributes can also be assigned to, so you can change the value of MyClass.i by assignment. | 25% |
| | |  | f7 | For example, the tricks list in the following code should not be used as a class variable because just a single list would be shared by all Dog instances: | 25% |
| 7 | Il n'a pas besoin d'être déclaré avant : il naît à sa première affectation. | `python-doc-classes` | f4 | Data attributes need not be declared; like local variables, they spring into existence when they are first assigned to. | 25% |
| | |  | f3 | Class attributes can also be assigned to, so you can change the value of MyClass.i by assignment. | 12% |
| 8 | Pour un attribut ordinaire, l'instance passe avant la classe lors de la lecture. | `python-doc-classes` | f2 | Valid attribute names are all the names that were in the class’s namespace when the class object was created. | 25% |
| | |  | f3 | Class attributes can also be assigned to, so you can change the value of MyClass.i by assignment. | 25% |
| 9 | Une liste ou un dictionnaire défini dans la classe reste un objet unique partagé par toutes les instances. | `python-doc-classes` | f7 | For example, the tricks list in the following code should not be used as a class variable because just a single list would be shared by all Dog instances: | 70% |
| | |  | f1 | Generally speaking, instance variables are for data unique to each instance and class variables are for attributes and methods shared by all instances of the class: | 40% |
| 10 | Crée toute liste ou tout dictionnaire propre à chaque objet dans avec . | `python-doc-classes` | f8 | Correct design of the class should use an instance variable instead: | 50% |
| | |  | f7 | For example, the tricks list in the following code should not be used as a class variable because just a single list would be shared by all Dog instances: | 25% |

## Termes en gras absents du glossaire

- variable d'instance
- variable de classe

## Sorties de commande sans date de relevé

- aucune
