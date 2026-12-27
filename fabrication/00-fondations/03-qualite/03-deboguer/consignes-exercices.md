# Consignes communes aux exercices 0.3-ex11 à ex13 (chapitre 3, « Déboguer »)

Décidées par l'intégrateur le 27 décembre 2026. Les règles des chapitres 1 et 2 valent ici
(`../01-tester-avec-pytest/consignes-exercices.md`, `../02-des-tests-utiles/consignes-exercices.md`), avec
`outils/production/consignes/exercice.md`, défauts compris.

- Dossiers dans `00-fondations/03-qualite/exercices/`, difficulté 1, statut `brouillon`.
- Ici, l'apprenante **corrige** un code qui contient des bugs, et écrit parfois le test de non-régression.
  On juge : 1) le code corrigé, avec des cas cachés calculés à la main ; 2) ses tests, s'il y en a : verts sur
  un code juste, rouges sur le code de départ (`lancer_tests.py`, copié tel quel dans `tests/`).
- Une correction de façade (cas particulier pour l'exemple de l'énoncé, `try/except` qui cache l'erreur,
  valeur en dur) est refusée, avec un message qui le dit.
- L'énoncé donne le symptôme, jamais la ligne ni la cause. Aucun commentaire du starter ne trahit le bug.
- On ne peut pas vérifier l'usage du débogueur : dis-le, et demande une trace courte vérifiable quand c'est utile
  (par exemple une valeur lue au bon moment, à écrire dans une constante).
- Pas de réseau, pas de date du jour, 8 pytest imbriqués au plus, 3 à la fois, solution sous 10 s.
- **Ne lance pas `check.py --production`** : l'intégrateur le fait. Retire tes caches. Aucun commit.

| Exercice | Dossier | Notions | Idée |
| --- | --- | --- | --- |
| 0.3-ex11 | `11-remonter-a-la-cause` | `trace-erreur`, `debogueur` ou `pdb` | Une petite compagnie de bus à Thiès (Sénégal) : trois fichiers, deux pannes avec traceback dont la cause est dans un autre fichier que la dernière ligne, et un total faux sans traceback. Awa corrige la cause. Elle note dans `enquete.py` deux valeurs lues au bon moment. |
| 0.3-ex12 | `12-garder-une-trace` | `logging` | Une station de pompage à Lomé, un programme qui tourne la nuit : remplacer des `print` par `logging` aux bons niveaux, avec une exception enregistrée, sans numéro de téléphone complet dans le journal. On juge le fichier de log et les niveaux, pas le texte exact. |
| 0.3-ex13 | `13-bilan-mener-l-enquete` | `methode-debogage` et tout le chapitre | Bilan. Trois plaintes de clients d'une boutique de crédit téléphonique à Tamatave (Madagascar) : reproduire chaque plainte par un test, trouver la cause, corriger. Une plainte vient d'un état gardé entre deux appels, une autre d'un bord. On juge les tests et le code. |
