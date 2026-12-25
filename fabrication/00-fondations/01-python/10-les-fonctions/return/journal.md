# Journal de production — 0.1/return

## Plan

- **Décisions** :
  - Fil rouge : Fatou et Ibrahima au marché de Sandaga à Dakar (calcul de commande de beignets, remise sur quantité, monnaie à rendre).
  - Progression : problème concret (`print` vs `return`), mécanisme en 3 étapes + analogie du guichet mobile money, retour implicite `None`, retour anticipé (*early return*) et `return` dans une boucle vs `break`, renvoi de plusieurs valeurs via un tuple.
  - Schéma SVG `assets/return-schema.svg` (`360 x 270`, texte >= 14 px) comparant `print()`, `return` et le renvoi de tuple.
- **Écarté** :
  - Le comportement de `return` dans un bloc `try ... finally` (cité dans `simple_stmts.html` 7.6) : les exceptions `try/finally` ne sont enseignées qu'au chapitre 14.
  - Le comportement de `return` dans un générateur (`StopIteration`) : les générateurs ne sont enseignés qu'au chapitre 12.
- **Doutes** :
  - Aucun doute technique ; toutes les notions préalables (`none`, `if`, `tuples`, `unpacking`, `pourquoi-fonctions`, `def`) précèdent `return`.

## Rédaction et relecture expert

- Relecture expert passée : 0 bloquant, 4 majeurs corrigés (retour à l'appelant plutôt qu'au programme principal, suppression de `SyntaxError` non sourcée, alignement de `compute_order(5, 100)`, renvois ajustés), 5 mineurs corrigés (`exécute` au lieu de `lit`, phrases ramenées à <= 20 mots, accord sur `voir cette valeur`).
- Termes nouveaux identifiés pour `docs/glossaire.md` : `return` (A), `early return` (A), `valeur de retour` (B).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Pour qu'une fonction donne son résultat au code qui l'appelle… » | f3 |
| « Quand Python exécute `return expression`, il réalise trois actions… » | f2, f3 |
| « L'instruction `return` ne peut apparaître qu'à l'intérieur… » | f1 |
| « En Python, dès que `return` s'exécute, la fonction s'arrête net… » | f3 |
| « `print()` convertit ses arguments en texte et les écrit… » | f7 |
| « `return` ne produit aucun affichage à l'écran… » | f3 |
| « En Python, même une fonction sans `return` renvoie toujours… » | f4 |
| « Quand Python atteint la fin du bloc d'une fonction sans avoir croisé… » | f6 |
| « Tu écris `return` tout seul, sans aucune expression après lui… » | f2, f6 |
| « Tu appelles seulement `print()` dans ta fonction… » | f4 |
| « Dans le mode interactif, Python masque `None`… » | f5 |
| « Tu peux toutefois voir cette valeur en entourant l'appel… » | f5 |
| « Python ne sort pas seulement de la boucle : il quitte immédiatement… » | f3 |
| « Une instruction `return` ne renvoie qu'un seul objet à la fois… » | f3 |
| « Python empaquette alors automatiquement ces valeurs dans un tuple… » | f8 |
