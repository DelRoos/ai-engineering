# Journal de production — 0.1/methodes

## Recherche

- **Décisions** : Utilisation des deux sources primaires officielles Python 3 : le tutoriel officiel (`9. Classes`, sections `9.3.3 Instance Objects`, `9.3.4 Method Objects` et `9.4 Random Remarks`) et la référence du modèle de données (`3. Data model`, section `3.2.8.2 Instance methods`), ainsi que `8. Errors and Exceptions` pour `TypeError`.
- **Écarté** : Blogs tiers ou tutoriels non officiels redondants avec la documentation Python officielle.
- **Doutes** : Aucun.

## Extraction

- **Décisions** : Extraction de 14 faits vérifiables (`f1` à `f14`) avec leurs citations exactes recopiées mot pour mot depuis `classes.html` et `datamodel.html` lus via `lire_page.py`.
- **Écarté** : Détails sur l'héritage (`9.5`) et les variables privées (`9.6`), qui appartiennent à d'autres leçons du chapitre 15 et du chapitre 16.
- **Doutes** : Aucun.

## Plan

- **Décisions** : Fil rouge de l'étal de beignets de Fatou à Sandaga (Dakar) et d'un stand de jus à Adjamé (Abidjan) pour montrer l'appel inter-méthodes. Schéma SVG en 5 étapes montrant la traduction `stand.sell(5)` -> `BeignetStand.sell(stand, 5)`.
- **Écarté** : `@classmethod` et `@staticmethod` (traités dans `methodes-classe-statiques`), et les méthodes spéciales `__str__` / `__eq__` (traitées dans `methodes-speciales`).
- **Doutes** : Aucun.

## Rédaction

- **Décisions** : Rédaction en français B1 avec tutoiement et phrases courtes. Deux exemples exécutables autonomes et deux erreurs fréquentes exécutables (`TypeError` sur oubli de `self` et masquage d'une méthode par un attribut). Deux mini-exercices pratiques faisant écrire du code.
- **Écarté** : Explications longues sur les descripteurs Python (hors niveau étape 0).
- **Doutes** : Aucun.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « En Python, les seules opérations comprises par une instance passent par le point… » | f1 |
| « Ces membres se rangent en deux familles : les attributs… » | f1 |
| « Ces attributs n'ont pas besoin d'être déclarés d'avance… » | f2 |
| « Une méthode, elle, est une fonction définie dans la classe… » | f3 |
| « En Python, rien ne bloque l'accès direct aux attributs de données… » | f14 |
| « Modifier un attribut sans passer par les méthodes risque donc de casser… » | f14 |
| « En réalité, la particularité d'une méthode est que Python passe l'instance… » | f4 |
| « L'appel stand.sell(5) est donc exactement équivalent à BeignetStand.sell(stand, 5). » | f5 |
| « De façon générale, appeler une méthode avec n arguments revient à… » | f6 |
| « Ce nom n'a aucun statut spécial pour Python, mais le respecter… » | f11 |
| « À l'intérieur d'une méthode, il n'existe aucun raccourci implicite… » | f9 |
| « Une méthode peut aussi appeler une autre méthode du même objet… » | f10 |
| « Tu n'es même pas obligé d'appeler une méthode tout de suite… » | f8 |
| « Il fabrique ensuite un objet méthode lié qui associe l'instance… » | f7 |
| « Cet objet garde l'instance dans son attribut __self__… » | f7 |
| « Si un attribut de l'instance porte le même nom qu'une méthode… » | f13 |
| « Comme Python envoie toujours l'instance en premier argument, la fonction reçoit… » | f12 |
| « Si tu crées un attribut de données qui porte le même nom qu'une méthode… » | f13 |
