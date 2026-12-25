# Journal de production — 0.1/parametres-speciaux

## Recherche et plan

- **Décisions** :
  - S'appuyer uniquement sur les sources officielles Python : tutoriel Python 3.15 section 4.9.3 (équivalent de l'ancienne 4.8.3), PEP 570 (`/`) et PEP 3102 (`*`).
  - Fil rouge : Fatou et Ibrahima au marché de Sandaga, Dakar (remises de caisse, reçus, enregistrement des ventes avec `**details`).
  - Analogie du bordereau de transfert d'argent (numéro + montant dans l'ordre sans étiquette avant `/`, options cochées par leur nom après `*`), avec sa limite explicite (Python lève `TypeError`, contrairement à un humain).
  - Trois exemples progressifs : `*` seul (options booléennes), `/` seul (éviter la collision avec `**kwargs`), puis combinaison `/`, standard et `*`.
- **Écarté** :
  - Parler des protocoles CPython / Argument Clinic ou du sous-typage Liskov (hors niveau 0.1).
  - Introduire `PEP` comme terme en gras dans le glossaire ; `PEP 570` est cité comme référence historique de Python 3.8 sans alourdir le vocabulaire.
- **Doutes** :
  - Aucun.

## Rédaction

- **Décisions** :
  - Rédaction en français B1, tutoiement, phrases courtes, 2 nouveaux termes de catégorie B (`paramètre seulement positionnel`, `paramètre seulement nommé`).
  - Les exemples qui montrent une `TypeError` utilisent `try/except TypeError` pour que chaque bloc reste exécutable et affiche la vraie erreur capturée sans interrompre le script.
  - Le schéma SVG (`400x220`, police `>= 14 px`, couleurs moyennes) montre les trois zones de `def f(pos1, /, std, *, kwd1):`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Par défaut, en Python, un appelant peut passer chaque argument par position ou en écrivant son nom » | f1 |
| « Deux symboles facultatifs, `/` et `*`, permettent de fixer des règles directement dans la ligne `def` » | f2 |
| « Ces deux marqueurs découpent la liste des paramètres en trois zones fixes » | f2 |
| « Avant `/` : ces paramètres sont des paramètres seulement positionnels » | f3 |
| « Entre `/` et `*` : ces paramètres restent positionnels ou nommés » | f4 |
| « Après `*` : ces paramètres sont des paramètres seulement nommés » | f5 |
| « Une fonction peut contenir uniquement `/`, uniquement `*`, les deux, ou aucun des deux » | f2 |
| « Pour rendre des paramètres seulement nommés, place le symbole `*` seul » | f5 |
| « Ce `*` agit comme une barrière : il interdit de passer les paramètres suivants par position » | f7 |
| « Tout paramètre écrit après `*args` devient lui aussi automatiquement seulement nommé » | f6 |
| « écrire `*` tout seul joue le rôle de mur sans capturer de valeurs supplémentaires » | f7 |
| « S'il n'a pas de valeur par défaut, il devient un paramètre nommé obligatoire » | f8 |
| « Pour rendre des paramètres seulement positionnels, place le symbole `/` juste après eux » | f3 |
| « S'il n'y a pas de `/` dans la signature, aucun paramètre n'est seulement positionnel » | f4 |
| « Cette syntaxe existe depuis Python 3.8 grâce à la PEP 570 » | f14 |
| « Tu la croises souvent dans l'aide de fonctions intégrées comme `pow(x, y, z=None, /)` » | f14 (et PEP 570) |
| « Le nom n'apporte rien / renommer le paramètre plus tard / imposer l'ordre / éviter les collisions avec `**kwargs` » | f12 |
| « En ajoutant `/` après `product`, la clé `"product"` peut alors entrer tranquillement dans `**details` » | f11 |
| « Dans une même fonction, tu peux combiner les trois zones » | f2 |
| « voici une règle simple pour choisir entre `/`, standard et `*` » | f12, f13 |
| « Symptôme : Python lève `TypeError` en indiquant qu'un paramètre seulement positionnel a été passé comme argument nommé » | f9 |
| « Symptôme : Python lève `TypeError` en disant que la fonction attend moins d'arguments positionnels » | f10 |
