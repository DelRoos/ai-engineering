# Journal de production — 0.1/unpacking

## Plan

- **Décisions** :
  - Structurer la leçon autour du fil rouge de Fatou et Ibrahima au marché de Sandaga (Dakar) : déballage d'une vente `(produit, prix, quantité)`, échange de prix `a, b = b, a`, capture des recettes intermédiaires avec `*`, et parcours d'une liste de ventes en boucle `for`.
  - Conserver un seul sujet (l'unpacking d'itérables en affectation et en boucle `for`) sans anticiper sur le déballage d'arguments de fonction (`*args`, `**kwargs`) qui relève du chapitre 11.
  - Introduire `unpacking` (catégorie A) comme unique nouveau terme technique du glossaire pour rester sous la limite de 3 termes par notion.
- **Écarté** :
  - Le déballage imbriqué complexe (`a, (b, c) = ...`) et `*args`/`**kwargs` dans les appels de fonction (chapitre 11).
- **Doutes** :
  - Aucun : les règles d'affectation, l'égalité de longueur, le tuple packing, les cibles étoilées (`*`), l'erreur `SyntaxError` sur `*a = ...` et l'usage en boucle `for` sont sourcés dans la documentation officielle Python et la PEP 3132.

## Rédaction

- **Analogies** : ouvrir un colis de livraison pour poser chaque article à sa place sur l'étal (limite : sans `*`, Python interdit de laisser un objet dans le carton sans variable).
- **Schéma** : `assets/unpacking-schema.svg` (`viewBox="0 0 400 250"`, police >= 14 px) montrant le déballage exact (3 pour 3) puis le déballage étendu avec `*`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « En Python, ce geste s'appelle l'unpacking (en français : déballage)… » | f1 |
| « Lorsque tu écris plusieurs noms de variables séparés par des virgules à gauche du signe =… » | f4 |
| « Python lit les éléments de droite à gauche et les range dans tes variables, de gauche à droite… » | f4 |
| « En Python, sans précaution particulière, le nombre de variables à gauche doit être exactement égal au nombre d'éléments à droite… » | f2 |
| « En écrivant price_b, price_a à droite, il fabrique d'abord un tuple en mémoire… » | f3 |
| « Ensuite seulement, il déballe ce tuple dans les variables de gauche : l'affectation multiple combine donc emballage puis déballage… » | f3 |
| « Python résout ce problème en plaçant un astérisque * devant une seule variable à gauche du signe =… » | f6 |
| « Python attribue d'abord les variables placées avant l'étoile, puis celles placées après l'étoile à partir de la fin… » | f5 |
| « Tous les éléments qui restent au milieu sont rangés automatiquement dans une liste affectée à la variable étoilée… » | f5 |
| « Tu ne peux mettre qu'une seule étoile par affectation… » | f6 |
| « La variable étoilée reçoit toujours une list, même s'il ne reste qu'un seul élément ou aucun… » | f5 |
| « S'il ne reste rien, elle vaut simplement [], à condition que les variables obligatoires aient toutes reçu une valeur… » | f5 |
| « Python appelle cela une affectation implicite, et même le déballage avec * y est autorisé… » | f8 |
| « Deux règles de syntaxe existent pour * : on ne peut pas mettre deux étoiles dans la même affectation, et une cible étoilée ne peut pas apparaître toute seule sans virgule… » | f6, f7 |
