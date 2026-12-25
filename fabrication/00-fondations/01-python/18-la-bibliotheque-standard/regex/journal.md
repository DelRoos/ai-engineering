# Journal de production — `0.1/regex`

## Recherche

- **Date** : 2026-12-17
- **Sources retenues** :
  - `python-doc-re` : documentation officielle du module `re` (`https://docs.python.org/3/library/re.html`), pour la syntaxe des motifs, les métacaractères, les quantificateurs, `search`, `match`/`prefixmatch`, `fullmatch`, `findall`, `sub`, `compile`, `Match.group()`.
  - `python-howto-regex` : guide officiel des expressions régulières (`https://docs.python.org/3/howto/regex.html`), pour le contraste `match` vs `search` et la recommandation d'utiliser les méthodes de `str` pour les textes fixes.
- **Note de version** : la documentation en ligne consultée est celle de Python 3.15.3, qui introduit `re.prefixmatch` comme synonyme recommandé de `re.match` (soft deprecated en 3.15). Comme la formation cible Python 3.11+, la leçon enseigne `re.match` tout en mentionnant `re.prefixmatch` pour les versions 3.15+.

## Plan

- **Décisions** :
  - Fil rouge : les messages SMS/mobile money et commandes de beignets de Fatou au marché de Sandaga (Dakar).
  - Un seul sujet : les bases pratiques du module `re` (raw strings, métacaractères de base `.`, `\d`, `\w`, `\s`, quantificateurs `*`, `+`, `?`, `{m,n}`, ancres `^`, `$`, fonctions `search`, `match`, `fullmatch`, `findall`, `sub`, `compile`, groupes `(...)` et `.group()`).
  - Schéma SVG : comparaison visuelle de la portée des 5 fonctions (`match`, `search`, `fullmatch`, `findall`, `sub`) sur une même chaîne.
- **Écarté** :
  - Lookaheads (`(?=...)`), groupes nommés (`(?P<name>...)`), quantification non gourmande (`*?`, `+?`), drapeaux avancés (`re.VERBOSE`, `re.MULTILINE`) — hors périmètre d'une première introduction en 0.1.
- **Doutes** : aucun.

## Rédaction

- **Décisions** :
  - Analogie du formulaire papier à cases typées, avec sa limite (taille fixe vs quantificateurs variables).
  - Deux exemples exécutables autonomes : extraction de montants (`search`, `group`, `findall`) et validation/nettoyage (`compile`, `fullmatch`, `sub`).
  - Erreur dédiée au piège classique `re.match` vs `re.search` et à l'oubli de tester `None`.
- **Table des affirmations** :

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Si Python rencontre une séquence qu'il ne connaît pas dans une chaîne normale, il affiche un `SyntaxWarning` » | f2 |
| « Dans une future version de Python, cette écriture provoquera même une `SyntaxError` » | f2 |
| « Dans une chaîne `r"..."`, Python garde l'antislash tel quel sans l'interpréter » | f1 |
| « Ainsi, `r"\d"` transmet bien les deux caractères `\` et `d` au module `re` » | f1 |
| « `.` (point) correspond à n'importe quel caractère, sauf un saut de ligne » | f3 |
| « `\d` correspond à un chiffre décimal (notamment `0` à `9`) » | f5 |
| « `\w` correspond à un caractère de mot : une lettre (y compris accentuée en Unicode), un chiffre ou le tiret bas `_` » | f6 |
| « `\s` correspond à un caractère d'espacement : espace, tabulation `\t` ou saut de ligne `\n` » | f7 |
| « `*` demande 0 répétition ou plus (le maximum possible) » | f8 |
| « `+` demande 1 répétition ou plus » | f9 |
| « `?` rend l'élément facultatif : 0 ou 1 répétition » | f10 |
| « `{m,n}` demande entre `m` et `n` répétitions… Si tu écris `{4}`, le motif exige exactement quatre répétitions » | f11 |
| « Le symbole `^` force la correspondance au début de la chaîne, et `$` la force à la fin (ou juste avant un saut de ligne final) » | f4 |
| « `re.search(pattern, string)` parcourt toute la chaîne de gauche à droite et s'arrête à la première correspondance » | f12 |
| « `re.match(pattern, string)` vérifie uniquement le tout début de la chaîne » | f13 |
| « Depuis Python 3.15, elle porte aussi le nom plus clair `re.prefixmatch` » | f13 |
| « `re.fullmatch(pattern, string)` exige que la chaîne entière corresponde au motif » | f14 |
| « Ces trois fonctions renvoient un objet `Match` si le motif est trouvé, ou `None` si rien ne correspond » | f12, f14, f15 |
| « Un objet `Match` est toujours évalué à `True` dans une condition `if`, tandis que `None` vaut `False` » | f15 |
| « Sur l'objet `Match` obtenu, `m.group(0)` (ou `m.group()`) renvoie toute la portion trouvée » | f18 |
| « Ensuite, `m.group(1)` renvoie le texte du premier groupe entre parenthèses » | f18 |
| « `re.findall(pattern, string)`… renvoie une liste de chaînes (ou une liste de tuples s'il y a plusieurs groupes de capture) » | f16 |
| « `re.sub(pattern, repl, string)` remplace chaque occurrence du motif par `repl` et renvoie la nouvelle chaîne » | f17 |
| « Si le motif n'apparaît pas, `re.sub` renvoie la chaîne d'origine sans erreur » | f17 |
| « appelle `re.compile(pattern)`. Tu obtiens un objet `Pattern` compilé une seule fois, plus efficace à réutiliser » | f19 |
| « garde `in` ou `str.replace()`, qui sont plus simples et plus rapides » | f20 |
| « En Python, `re.match` ne cherche qu'au tout début de la chaîne » | f13 |
| « `re.fullmatch` quand tu veux valider la chaîne entière » | f14 |

## Relecture expert et corrections

- **Relecture expert** (`relecteur-expert`) :
  - **Bloquants résolus** :
    - Retrait de `<Vocabulaire>` de `lecon.mdx` (il appartient à `cadre.mdx` lors de l'assemblage du chapitre).
    - Enrichissement de la prose pour dépasser 1 200 mots hors `<Vocabulaire>` (quantificateurs gloutons, différence `^...$` vs `re.fullmatch`, `re.findall` avec 0 / 1 / plusieurs groupes, deuxième `<Erreur>` sur `None.group()`).
    - Refonte de `assets/regex-schema.svg` (`viewBox="0 0 400 340"`, police 16 px, espacement sans chevauchement, résultat montré pour `re.sub`).
  - **Majeurs résolus** :
    - Ajout de `f13b` (`re.prefixmatch` en Python 3.15) et précision de compatibilité Python 3.11–3.14 dans `lecon.mdx`.
    - Mise à jour de `f11` pour couvrir `{m}` et de `f16` pour le cas 1 groupe de `re.findall`.
    - Harmonisation du vocabulaire : passage de `motif` (*pattern*) en catégorie B dans le texte, ajout de `quantificateur` (*quantifier*) et `ancre` (*anchor*).
    - Restructuration des deux `<Erreur>` en Symptôme / Cause / Correction avec code exécutable.
    - Alignement de la consigne du mini-exercice 2 avec `\w+` (`_`).
  - **Mineurs résolus** :
    - Précision Python 3.12 pour `SyntaxWarning`, condition « par défaut » pour `.`, `^` et `$`, reformulation de `None` évalué à `False`, accents corrigés (`reçu`), phrases ramenées à <= 20 mots.
- **Vérification finale** : `contenu.py --executer` (0 bloquant, 0 alerte) et `sources.py` (0 bloquant, 1 alerte mineure sur l'exemple Fil rouge « FCFA » sans renvoi).
