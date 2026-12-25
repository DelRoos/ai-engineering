# Journal de fabrication — `0.1/main`

## Plan

- **Décisions** : ancrer la leçon au marché de Sandaga à Dakar avec Fatou et Ibrahima (`billing.py`, `daily_report.py`, `sandaga`). Couvrir le mécanisme complet : exécution des instructions de haut niveau au premier import, valeur de `__name__` selon le contexte (import, paquet, exécution directe), environnement de premier niveau (les 5 cas officiels), `if __name__ == "__main__":`, bonne pratique `main()` + `sys.exit(main())` (et piège du retour d'une chaîne de caractères), et `__main__.py` avec `python3 -m`.
- **Écarté** : `import __main__` (usage avancé pour REPL/débogueurs comme `pdb`, hors portée d'une introduction en étape 0) et `zipapp` détaillé (mentionné brièvement pour expliquer pourquoi `__main__.py` n'a pas de `if __name__ == "__main__":`).
- **Doutes** : aucun doute technique ; tous les faits s'appuient sur la documentation officielle Python 3 (`6.1.1. Executing modules as scripts` et `__main__ — Top-level code environment`).

## Rédaction

- **Structure** : problème concret d'Ibrahima (`billing.py` importé dans `daily_report.py`) → exécution au premier import → variable globale `__name__` et environnement de premier niveau → analogie de la fiche de recette + schéma SVG → `if __name__ == "__main__":` + Exemple 1 → fonction `main()` et `sys.exit(main())` + `<Attention>` + Exemple 2 → `__main__.py` et `python3 -m` → 2 `<Erreur>` fréquentes → 2 `<MiniExercice>` → À retenir.
- **Écarté** : création de vrais sous-dossiers pour un import multi-fichiers dans les blocs exécutés par `contenu.py --executer` (chaque bloc Python devant tourner seul). Les cas multi-fichiers et paquets sont expliqués dans le texte, le schéma SVG et les mini-exercices.
- **Doutes** : vérifier le nombre exact de mots, la longueur des phrases (<= 20 mots) et la sortie exacte de l'Exemple 2 avec `contenu.py --executer`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Un fichier `.py` ne contient pas seulement des définitions de fonctions ou de classes. » | f2 |
| « Lorsque Python charge un module pour la première fois, il exécute toutes ces instructions pour l'initialiser. » | f2 |
| « Le même problème arrive quand tu lances un **test unitaire** (*unit test*), un code qui vérifie une fonction. » | f18 |
| « Tes tests déclenchent alors le script entier sans le vouloir. » | f18 |
| « Python exécute ces instructions uniquement lors du premier chargement du module. » | f2 |
| « Dans chaque module, Python crée automatiquement une variable globale spéciale nommée **`__name__`**. » | f1 |
| « Cette variable contient une chaîne de caractères qui indique comment Python a chargé le fichier. » | f1 |
| « **Lors d'un import**, `__name__` prend le nom du module, en général le nom du fichier sans `.py`. » | f5 |
| « Si le fichier fait partie d'un **package**, `__name__` inclut aussi le chemin du paquet parent… » | f6 |
| « **Lors d'un lancement direct**, Python exécute le fichier dans l'environnement principal, appelé environnement de premier niveau. » | f7 |
| « Dans ce cas, `__name__` vaut la chaîne spéciale **`"__main__"`**. » | f3, f7 |
| « Cet environnement de premier niveau est le **point d'entrée** (*entry point*) du programme… » | f8 |
| « Python attribue `"__main__"` à `__name__` dans cinq situations précises… » | f9 |
| « La limite de cette image est simple : lors du premier import, Python exécute quand même les définitions… » | f2 |
| « Pour séparer le code réutilisable du code de lancement, place ce dernier à la fin du fichier sous la condition `if __name__ == "__main__":`. » | f4 |
| « Lorsque tu lances le fichier directement, la condition est vraie et le bloc s'exécute. » | f3 |
| « Lorsque tu importes le module, `__name__` vaut le nom du module, donc Python ignore ce bloc. » | f4, f5 |
| « La documentation officielle conseille de garder le bloc sous `if __name__ == "__main__":` le plus court possible. » | f10 |
| « La bonne pratique consiste à regrouper le comportement principal dans une fonction appelée `main()`… » | f10 |
| « En Python, une variable créée dans un bloc `if` au niveau du module devient une variable globale à tout le module. » | f11 |
| « Les autres fonctions du fichier risquent alors de lire cette variable globale par erreur… » | f11 |
| « Enfermer ce code dans `main()` garde ces variables locales et rend les autres fonctions faciles à importer et à tester. » | f10, f11 |
| « Tu verras souvent l'écriture `sys.exit(main())` en bas des scripts Python. » | f12 |
| « Elle devient très utile si tu transformes plus tard ton programme en commande installée avec `pip`. » | f19 |
| « Dans ce cas, `main()` doit renvoyer un entier (comme `0` pour signaler un succès) ou `None`… » | f12 |
| « Ne renvoie jamais une chaîne de caractères depuis `main()` si tu l'enveloppes dans `sys.exit(main())`. » | f13 |
| « La fonction `sys.exit()` traite toute chaîne comme un message d'erreur : elle l'affiche sur la sortie d'erreur et termine le programme avec le code `1`, signe d'échec. » | f13 |
| « Pour que cette commande fonctionne, place un fichier nommé `__main__.py` à l'intérieur du dossier `sandaga/`. » | f14 |
| « Python exécute automatiquement ce fichier `__main__.py` lorsque tu appelles le paquet avec `-m`. » | f14 |
| « Ce fichier sert le plus souvent à offrir une interface en ligne de commande à ton paquet. » | f14 |
| « À la différence d'un module ordinaire, un fichier `__main__.py` ne contient en général pas de bloc `if __name__ == "__main__":`. » | f15 |
| « Il reste très court et se contente d'importer les fonctions depuis les autres modules du paquet pour les exécuter. » | f15 |
| « Dans un package en dossier, un test `if __name__ == "__main__":` fonctionne pourtant lors d'un import. » | f20 |
| « En revanche, il échoue lors d'un import si `__main__.py` est placé à la racine d'une archive `.zip`. » | f17 |
| « Garder un fichier `__main__.py` minimal sans ce test reste donc plus cohérent. » | f17 |
