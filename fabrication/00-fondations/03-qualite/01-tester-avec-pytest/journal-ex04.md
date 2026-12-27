# Journal — Exercice 0.3-ex04, « Partager un stock entre deux fichiers de tests »

Écrit le 27 décembre 2026.

## Choix

- Données et règle inventées, différentes des leçons : un dictionnaire article → boîtes. Il est plat :
  `MORNING.copy()` est donc une réponse valable, sans piège de copie superficielle.
- La fixture s'appelle `pharmacy_stock`, pas `stock`, pour ne pas la confondre avec le module `stock.py`.
- Dans le starter, la fonction n'a pas son décorateur et les tests n'ont pas leur paramètre : ce sont les
  deux gestes à apprendre. L'énoncé donne le contenu du stock en tableau, jamais en Python.
- `ValueError` (stock insuffisant) est dans le code, mais pas demandé : c'est le sujet de l'ex03.
- `tests/conftest.py` n'est pas la copie du modèle : il vérifie `CHECK_TARGET`, mais n'ajoute pas `starter/`
  à `sys.path`, pour que les deux `conftest.py` ne se croisent pas. Rien n'est importé depuis `starter/`.

## Comment les tests jugent

| Contrôle | Moyen | Ce qu'il attrape |
| --- | --- | --- |
| Fixture de `conftest.py` utilisée | Une fixture de même nom, au stock vide, ajoutée à la fin de son `conftest.py` : chaque test doit cesser de réussir | Stock ou fixture recopiés dans un fichier de tests, test vide |
| Vrai résultat vérifié | Version `all_wrong` : chaque test doit échouer | `assert` oublié |
| Stock neuf | Deux tests ajoutés (`probe.py`) : le premier vide le stock, le second doit le retrouver | `scope` `module` ou `session`, liste globale, même si ses propres tests sont verts |
| Indépendance | Ordre inverse, puis un par un (le dernier est déjà premier dans l'ordre inverse) | Test qui dépend d'un autre |
| Comportements surveillés | Quatre versions fausses | Quantité, dernières boîtes, autres articles, article oublié |

Si un test échoue sur le code juste, il est relancé seul : s'il réussit, le message parle de donnée partagée.
Sans problème, une vérification fait 12 lancements de pytest. Les deux premiers contrôles passent avant les
autres : avec `-x`, un test vidé est refusé après 3 lancements.

## Défauts trouvés et corrigés

- Machine chargée (charge de 60 à 150) : un lancement dépassait 15 s, et une réponse valable était refusée
  avec un faux diagnostic. Un lancement trop long est maintenant refait seul. S'il échoue encore, le message
  parle du PC occupé, pas des tests de l'apprenante.
- `assert` ajoutait des lignes techniques aux messages : remplacé par `raise AssertionError`.
- Une erreur de syntaxe donnait un message sur le calcul : elle a son propre message.

## Essais du 27 décembre 2026 (charge de la machine : 33 à 46)

- `check.py --cible solution` : 18 tests au vert en 24,7 s, à une charge de 32. Starter : 18 échecs, un seul message.
- **`check.py --production` : aucun résultat.** Il a été arrêté, car la machine était trop chargée.
  L'intégrateur le lance, machine calme. La durée sous charge ne prouve pas la limite de 30 s.
- Contrôles statiques de `check.py` lancés à part (messages, fuite de la solution, documentation, secrets) :
  0 bloquant, 0 alerte. `ruff check` sur `solution` et `tests`, `ruff format --check` : au vert.
- Les 15 mutants de `conftest.py` et des tests, et les 11 réponses vides de la fixture, échouent dès le
  premier lancement. Les réponses vides des quatre tests passent ce premier lancement. L'essai « tests
  vides » montre que le contrôle suivant les refuse, sur les deux tests de `test_remove.py`.
- Variantes acceptées : copie d'une constante ; `yield`, autres montants, autre ordre et test en plus ;
  deuxième fixture ; `name=` et `parametrize`.
- Variantes refusées, avec un message juste : starter, tests vides, sans `assert`, `scope` session et
  module, liste globale, session avec des totaux ajustés à l'ordre, stock ou fixture recopiés, sans
  décorateur, sans paramètre, une seule boîte vendue, mauvais nombre, erreur de syntaxe.
