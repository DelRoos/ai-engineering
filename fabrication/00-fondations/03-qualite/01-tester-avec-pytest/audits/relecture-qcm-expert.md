# Relecture expert du QCM 0.3, chapitre 1 (27 décembre 2026)

Fichier relu : `00-fondations/03-qualite/qcm/01-tester-avec-pytest.yaml`

**Verdict : 0 bloquant, 3 importants, 5 mineurs.** Les 18 clés de réponse sont justes. Une seule question, q14, a un distracteur défendable à la lettre. Aucun fichier du dépôt n'a été modifié.

## Bloquant

Aucun.

## Important

**1. [important] 0.3-q14 (question) : le choix a répond aussi à la question telle qu'elle est écrite.**
- Problème : on demande « Quelle solution supprime le fichier à chaque lancement de ce test, même s'il échoue ? ». Le choix a (créer, supprimer, puis `yield`) supprime bien le fichier à chaque lancement. L'explication le rejette parce que le test ne peut plus le lire, mais l'énoncé ne pose pas cette condition.
- Preuve : choix a rejoué. Le test s'arrête sur `FileNotFoundError` et il ne reste aucun fichier dans le dossier. La condition écrite est donc remplie.
- Correction minimale, dernière phrase de l'énoncé :
  > Quelle solution laisse le test lire le fichier, puis le supprime toujours, même si le test échoue ou s'il est lancé seul ?

**2. [important] 0.3-q14 (scénario) : reprise de l'exemple 3 de la leçon 1.6.**
- Problème : `consignes/qcm.md` interdit de reprendre un exemple « même avec d'autres noms ».
- Preuve : le cours a `amounts_for_test.txt`, une fixture avec `yield`, `path.unlink()`, et la phrase « Si tu avais écrit `path.unlink()` à la fin du test, l'`assert` faux aurait arrêté le test avant cette ligne ». Le QCM a `names_for_test.txt` et la même situation.
- Remplacement conseillé. Il règle aussi le point 1. Je l'ai exécuté : `1 failed, 1 passed`, fichier créé 2 fois, supprimé 2 fois, rien ne reste.

````yaml
    question: |
      À Porto-Novo, Fidèle teste la lecture d'une liste d'élèves :

      ```python
      from pathlib import Path

      import pytest


      @pytest.fixture
      def names_file():
          path = Path("names_for_test.txt")
          path.write_text("Codjo\nAfi\n", encoding="utf-8")
          yield path
          path.unlink()


      def test_first_name(names_file):
          assert names_file.read_text(encoding="utf-8").startswith("Afi")


      def test_name_count(names_file):
          assert len(names_file.read_text(encoding="utf-8").splitlines()) == 2
      ```

      Il lance tout le fichier. Le premier test échoue, le second réussit. Qu'est devenu `names_for_test.txt` ?
    choix:
      - id: a
        texte: "Il est resté : le premier test a échoué avant `path.unlink()`"
        explication: "Faux. Ce serait le cas si `path.unlink()` était à la fin du test. Ici, la ligne est dans la fixture, et pytest y revient même après un échec."
      - id: b
        texte: "Il a été créé une fois, puis supprimé après le second test"
        explication: "Faux. Par défaut, pytest exécute la fixture de nouveau pour chaque test. Il faudrait un scope plus long pour garder le même fichier."
      - id: c
        texte: "Il a été supprimé avant le premier test, qui n'a rien pu lire"
        explication: "Faux. La fixture se met en pause au `yield`. Le test tourne pendant cette pause, donc le fichier existe encore."
      - id: d
        texte: "Il a été créé deux fois, puis supprimé après chacun des tests"
        explication: "Juste. pytest exécute la fixture pour chaque test. Il la reprend après le `yield` quand le test est fini, même s'il a échoué."
    bonnes_reponses: [d]
````

**3. [important] 0.3-q05 : copie de l'exemple 2 de la leçon 1.3.**
- Problème : même déroulé que l'exemple, avec la même conclusion. Seuls les noms changent.
- Preuve : le cours montre deux échecs, une correction, `python -m pytest --lf -v`, `rerun previous 2 failures`, deux `PASSED`. Il conclut : « Mais `--lf` n'a rien dit des quatre autres. Ta correction a pu en casser un », puis parle du commit. Le mini-exercice 2, étape 3, redit la même chose.
- Remplacement : une autre question sur la liste des échecs connus. Règles du cours utilisées : « Un test en sort quand il réussit » et « relance seulement les tests de cette liste ».
- Comportement rejoué : premier `--lf`, `1 failed, 1 passed` ; second `--lf`, `rerun previous 1 failure`, un seul test lancé.

```yaml
    question: |
      À Antananarivo, Rado calcule le temps d'attente d'un dispensaire. `test_clinic.py` contient trois tests. Il lance tout : `2 failed, 1 passed`. Il corrige une partie de `clinic.py`, puis lance `python -m pytest --lf`. Le bilan dit `1 failed, 1 passed`. Sans rien changer, il relance la même commande. Combien de tests tournent cette fois ?
    choix:
      - id: a
        texte: "Trois : pytest relance tout le fichier tant qu'un test échoue"
        explication: "Faux. `--lf` ne choisit pas un fichier entier. Il relance seulement les échecs connus."
      - id: b
        texte: "Deux : la liste garde les échecs du premier lancement complet"
        explication: "Faux. La liste change à chaque lancement. Un test en sort quand il réussit."
      - id: c
        texte: "Un : le test réparé est sorti de la liste des échecs connus"
        explication: "Juste. Il reste un seul échec dans la liste. Quand il sera réparé, Rado devra encore lancer tous les tests : sa correction a pu en casser un autre."
      - id: d
        texte: "Aucun : `--lf` affiche de nouveau le résultat déjà enregistré"
        explication: "Faux. `--lf` lit la liste des échecs, puis lance vraiment ces tests. Le résultat affiché est neuf."
    bonnes_reponses: [c]
```

## Mineur

**4. [mineur] 0.3-q17 : le bilan attendu est celui du cours.**
- Preuve : l'exemple 1 de la leçon 1.8 finit par `2 failed, 4 passed`, exactement la bonne réponse. On peut la reconnaître sans compter.
- Second défaut : l'explication de c ne vise pas la bonne confusion. « L'échec de 5 ans n'arrête que son propre test » ne dit pas pourquoi quelqu'un compterait 1 échec et 5 réussites.
- Correction : ajoute la ligne `(40, 300),` au tableau. Relevé : `2 failed, 5 passed`. Les choix deviennent :
  - a : `1 failed, 1 passed`, explication inchangée.
  - b : `2 failed, 4 passed`, explication inchangée.
  - c : `1 failed, 6 passed`. « Faux. Deux lignes échouent : 5 ans et 17 ans. Chaque ligne est un test à part, donc le bilan compte deux échecs. »
  - d : `2 failed, 5 passed`. « Juste. Six lignes donnent six tests, dont deux échouent. Avec `test_senior_fare`, cinq réussissent. »

**5. [mineur] 0.3-q01 et 0.3-q09 : « F » au lieu de « FCFA ».**
- Preuve : `AGENTS.md` § 5 demande des prix en FCFA, et le cours écrit toujours FCFA. Dans ce chapitre, `F` désigne aussi un test échoué.
- Correction : écris « FCFA » dans les énoncés, les choix et les explications.
  - q01 : « 25 FCFA la page », « 15 FCFA », « 99 pages coûtent 2 475 FCFA, et une page de plus 25 FCFA ».
  - q09 : « 500 FCFA jusqu'à 5 km inclus, 1 000 FCFA au-delà ».

**6. [mineur] 0.3-q10 : prix sans monnaie.**
- Preuve : à Tunis, `1_000` se lit comme 1 000 dinars, ce qui n'a pas de sens pour un parking.
- Correction : « À Tunis, Yacine teste le prix d'un parking, en millimes, selon le nombre d'heures (tarif inventé). »

**7. [mineur] 0.3-q06 : sortie coupée sans le dire, et explication ambiguë.**
- Preuve : la vraie sortie de `--collect-only -q` se termine par `6 tests collected in 0.05s`. L'énoncé dit « Il affiche ses tests », sans annoncer un extrait.
- Correction, énoncé : « Voici un extrait de la sortie de `python -m pytest --collect-only -q` : »
- Correction, explication de a : « Juste. `-k` regarde le nom de la fonction et celui du fichier. Pour ces deux tests, `child` est dans l'un de ces noms, et `night` dans aucun. »

**8. [mineur] 0.3-q12 : proche du mini-exercice `pytest-raises-2`.**
- Preuve : même structure (deux `raise ValueError` à la suite, un seul motif par appel). La solution du cours dit « chaque appel remplit une seule condition de refus ».
- Avis : la question est différente, car on lit un échec et on choisit la réparation. Je la garderais. Le mainteneur peut trancher.

## Ce qui a été vérifié

**Code et sorties.** Tout a été rejoué avec Python 3.14.8 et pytest 9.0.3.
- Les sorties de q03, q04, q05, q07, q10, q11 et q12 sont conformes aux relevés, hors durées.

| Question | Résultat rejoué |
| --- | --- |
| q02 | 60 sacs donnent 3 camions |
| q06 | `-k "child and not night"` : 2 choisis ; `-k child` : 4 |
| q09 | a : 1 rouge ; b : 0 ; c : 2 ; d : 1 |
| q11 | a et b verts ; c et d rouges, `DID NOT RAISE` |
| q12 | a et c verts ; b et d rouges |
| q13 | 2 passed |
| q14 | b : fichier resté ; c : resté si le test est lancé seul ; d : supprimé |
| q15 | seul a marche ; b, c, d donnent `fixture 'prices' not found` |
| q16 | 3 lectures en scope `module`, soit 9 s |
| q17 | 2 failed, 4 passed ; avec une boucle : 1 failed, 1 passed |
| q18 | 3 passed ; avec `(0, 0)` : 1 failed |

**Cours.** Chaque réponse s'appuie sur une phrase du cours actuel. L'objectif O1 et les 8 notions correspondent à la fiche, avec au moins 2 questions par notion.

**Équilibre.**
- Bonnes réponses : a 4, b 5, c 5, d 4.
- Niveaux : 5, 9 et 4 questions.
- Longueur : la bonne réponse n'est jamais nettement la plus longue. Elle est seule la plus courte dans q01, q07 et q11, avec 2 caractères d'écart au plus dans q01 et q07, et 5 dans q11.
- Aucune phrase de plus de 20 mots, hors code.

**Format et langue.** `outils/qcm.py … --valider` : 0 bloquant, 0 alerte. Tutoiement et termes du glossaire : rien à signaler.

**À refaire après correction.** Le tableau des preuves et la partie « Équilibre » de `fabrication/00-fondations/03-qualite/01-tester-avec-pytest/journal-qcm.md` doivent suivre q05, q14 et q17.

## Ce que je n'ai pas pu vérifier

- Les fonctions absentes des énoncés (`water_bill`, `order_price`, `clinic.py`, `parking_price`, `fare`, `tray_count`, et le calcul des camions de q02) : je les ai réécrites pour obtenir les valeurs montrées.
- Les durées affichées, comme `4.62s` dans q07 : elles changent à chaque lancement.
- Les 3 secondes de lecture de q16 : j'ai compté les lectures, pas mesuré le temps.
- Le rendu sur Ubuntu/WSL et l'affichage sur la plateforme : tout a été lancé sur macOS, et je n'ai pas ouvert la plateforme.
- La ressemblance avec les exercices : j'ai lu seulement le début des énoncés ex01 à ex05, sans y voir de copie.

Dossier de rejeu : `/private/tmp/claude-501/s/905996829603/scratchpad/ch1/relecture-qcm/`
