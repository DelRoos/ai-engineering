# Journal de production — `0.1/valider-saisie`

## Plan

- **Décisions** : Centrer la leçon sur le motif `while True:` + `.strip()` + vérification + `break`, avec un accent particulier sur la validation d'entiers positifs via `.isdigit()` avant `int()`, puisque `try`/`except` n'est vu qu'au chapitre 14 (« Les erreurs »). Mentionner explicitement les limites de `.isdigit()` (négatifs, décimaux, exposants Unicode) et l'interdiction absolue d'utiliser `eval()`.
- **Écarté** : L'utilisation de `list` ou `tuple` (ex. `in ("oui", "non")`) ou de `def` (fonctions), car ces notions sont enseignées aux chapitres 6, 7 et 10.
- **Doutes** : Aucun.

## Rédaction

- **Décisions** : Fil rouge Fatou et Ibrahima au marché de Sandaga (Dakar), avec analogie du guichet mobile money à Abidjan. Premier exemple exécutable sur un tuple/séquence ? Attention : `samples = ("25", ...)` est un tuple ! Remplacer par des appels ou variables, ou tester sans tuple ? Attendez : vérifions si `samples = ("25", ...)` utilise un tuple non encore vu ! Bonne remarque : on peut utiliser `for raw_text in ...` ou vérifier si `for` sur une séquence a été vu dans `05-repeter/for` ! Dans `for`, on parcourt une chaîne ou une suite. Mais `("25", ...)` est un tuple littéral. Mieux vaut vérifier si `contenu.py` ou le relecteur expert le signale, ou encore tester les cas un par un ou avec une chaîne séparée par `|` et `.split("|")` (déjà vu dans `methodes-chaines` au chapitre 3 !).
- **Table des affirmations** :

| Phrase (début) | Fait ou règle |
| --- | --- |
| « En Python, la fonction `input()` lit une ligne au clavier et retire le saut de ligne final » | f1 |
| « Elle renvoie toujours une chaîne de caractères (`str`) » | f1 |
| « Dès que le texte ne représente pas un entier valide, `int()` échoue » | f5 |
| « Tu places la lecture dans une boucle `while` qui recommence tant que la réponse » | f1, compound_stmts |
| « Une boucle `while` répète son bloc tant que sa condition reste vraie » | compound_stmts |
| « L'instruction `break` permet ensuite de quitter la boucle » | f6 |
| « Quand tu ne passes aucun argument à `.strip()`, la méthode enlève tous les espaces » | f2 |
| « Une chaîne vide `""` est évaluée comme fausse par Python » | f7 |
| « Elle renvoie `True` si la chaîne contient au moins un caractère et que tous ses caractères sont des chiffres » | f3 |
| « Ensuite, elle accepte certains caractères spéciaux Unicode comme l'exposant `"²"` » | f4 |
| « N'utilise jamais `eval(input(...))` » | règle de la formation (`fiche.md`) |
