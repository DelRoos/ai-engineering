# Journal de fabrication — `0.1/heritage`

## Plan

- **Décisions** : ancrer la leçon à la gare routière d'Adjamé à Abidjan (Kouassi, déjà présenté dans le chapitre 15), avec la gestion de colis (`Parcel`, `RefrigeratedParcel`, `ExpressParcel`, `InsuredParcel`). Couvrir exactement les points demandés : classe parente et sous-classe, recherche récursive des attributs jusqu'à `object`, redéfinition (*overriding*), `super().__init__()` et `super().methode()`, `isinstance()` et `issubclass()`, et pourquoi éviter les hiérarchies profondes ou l'héritage multiple complexe.
- **Écarté** : l'héritage multiple détaillé (algorithme C3 de MRO) et les classes abstraites (`abc.ABC`), qui seront traités dans une leçon dédiée du chapitre 16 (`classes-abstraites`), ainsi que la composition (`composition`), qui suit juste après `heritage`.
- **Doutes** : aucun doute technique ; tous les faits s'appuient sur la documentation officielle Python 3 (`9.5. Inheritance` et `Built-in functions`).

## Rédaction

- **Structure** : problème concret de Kouassi à Abidjan → classe parente et sous-classe (`class Enfant(Parent):`) → résolution récursive jusqu'à `object` → analogie de la fiche d'envoi + schéma SVG → redéfinition (*overriding*) et `super()` + Exemple 1 → `isinstance()` et `issubclass()` + Exemple 2 → appel de méthode redéfinie via `self` + Exemple 3 → quand éviter l'héritage profond (`<Attention>`) → 2 `<Erreur>` fréquentes → 2 `<MiniExercice>` → À retenir.
- **Écarté** : l'ancienne syntaxe `super(Classe, self)` (Python 2 / cas avancés), inutile ici puisque `super()` sans argument est la norme en Python 3.11+.
- **Doutes** : vérifier le nombre exact de mots, la longueur des phrases et l'exécution des blocs Python avec `contenu.py --executer`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Pour créer une sous-classe, tu places le nom de la classe parente entre parenthèses… » | f1 |
| « Python exige simplement que la classe parente soit accessible dans la portée… » | f2 |
| « Quand tu crées une instance de `ExpressParcel`, rien ne change dans l'écriture… » | f4 |
| « Lorsqu'il construit la classe enfant, Python garde en mémoire le lien vers sa classe parente. » | f3 |
| « S'il ne trouve rien, il remonte dans la classe parente, puis dans la parente de la parente… » | f3 |
| « En Python, toutes les classes héritent finalement d'une classe racine appelée `object`. » | f7 |
| « En Python, quand une méthode de la classe parente appelle une autre méthode sur `self`… » | f6 |
| « Une sous-classe peut aussi **redéfinir** (*override*) n'importe quelle méthode… » | f5 |
| « Dans une méthode, `super()` renvoie un objet intermédiaire qui délègue l'appel… » | f8 |
| « Tu peux l'appeler sans aucun argument : Python retrouve automatiquement la classe… » | f9 |
| « En héritage simple, `super()` évite d'écrire le nom de la classe parente en dur… » | f10 |
| « Avec l'héritage, retiens une règle essentielle : `isinstance(objet, Parcel)` renvoie `True`… » | f11 |
| « Pour tester directement la relation entre deux classes, sans créer d'instance, Python propose `issubclass`… » | f12 |
| « Petite subtilité utile à connaître : Python considère qu'une classe est toujours une sous-classe d'elle-même. » | f12 |
| « Comme `isinstance()`, `issubclass()` accepte aussi un tuple de classes en second argument… » | f13 |
| « En revanche, si tu passes autre chose qu'une classe en premier argument, Python lève une `TypeError`. » | f13 |
| « En Python, les méthodes d'une classe parente n'ont aucun privilège spécial… » | f6 |
| « Python autorise aussi l'**héritage multiple**… mais il doit alors recalculer dynamiquement l'ordre… » | f14 |
