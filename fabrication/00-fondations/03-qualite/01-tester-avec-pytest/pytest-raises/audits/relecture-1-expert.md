# Relecture expert : `0.3/pytest-raises` (27 décembre 2026)

**Verdict : 0 bloquant, 3 majeurs, 10 mineurs.** La leçon est techniquement juste dans l'ensemble. Il reste une explication à redresser (M1) et deux passages du cours à compléter. Je n'ai rien modifié dans la leçon.

Leçon : `fabrication/00-fondations/03-qualite/01-tester-avec-pytest/pytest-raises/lecon.mdx`. Les numéros de ligne renvoient à ce fichier, sauf mention contraire.

## Bloquants

Aucun.

## Majeurs

**M1. [majeur] lecon.mdx:213-217 (et 379) : la règle énoncée ne correspond ni à l'exemple ni exactement à sa source.**
- La leçon titre « Une seule instruction dans le bloc », puis écrit « une **ligne** de préparation peut lever l'erreur […] C'est ce que tu viens de voir avec `int` ».
- Dans l'exemple 2, `compute_fee(int("499 FCFA"))` est déjà **une seule instruction, sur une seule ligne**. Le piège venait d'un second *appel*, placé dans les arguments.
- Preuve : `ruff check --select PT012` ne signale rien sur ce `test_form.py`. Il signale seulement le bloc à deux instructions des lignes 224-226.
- La source (f9) dit « a single simple statement ». Elle ne dit pas « seulement l'appel qui doit lever l'erreur ». Le renvoi `[^ruff-pt012]` prouve donc moins que la phrase (défauts 1 et 10).
- Awa peut conclure qu'« une seule ligne » suffit, alors que l'exemple montre le contraire.
- Correction :
  - Donner la règle de Ruff avec son renvoi : une seule instruction simple.
  - Ajouter, sans renvoi, la règle plus stricte de la leçon : un seul appel, avec les valeurs préparées avant.
  - Reformuler la première raison : « une préparation, même écrite dans la même ligne comme `int(...)`, peut lever l'erreur à la place ».

**M2. [majeur] lecon.mdx:98 : cas du `.venv` non activé incomplet.** Écart avec la règle 7 corrigée.
- La leçon ne cite que `No module named pytest`. Or avec la commande enseignée, `python -m pytest`, Ubuntu répond `Command 'python' not found, did you mean: …`. Awa verra donc un message que la leçon n'annonce pas.
- Il manque aussi « n'installe rien ».
- Correction : reprendre la formule de `premier-test/lecon.mdx:284`, soit les deux messages, ne rien installer, relancer `source`.

**M3. [majeur] lecon.mdx:134-141 : sortie sans date et non annoncée comme extrait.** Règle 4 et défaut 11.
- Le bloc `DID NOT RAISE` suit directement « relance la même commande ». Il manque avant lui `collected 2 items`, `F.` et le titre `FAILURES`. Il manque après lui le résumé et `1 failed, 1 passed`.
- Le contenu est exact, je l'ai rejoué. `tableau-faits.md` indique « aucune » sortie sans date : l'outil a manqué celle-ci.
- Correction : « Voici le cœur du rapport (extrait, sortie relevée le 27 décembre 2026) : ». Ajouter que la fin affiche `1 failed, 1 passed`, car le test de 500 001 reste vert.

## Mineurs

**m1. lecon.mdx:71 : « Ce test reste vert avec ou sans erreur ».** Trop large.
- Rejoué avec `compute_fee("499")` dans le même `try` : `1 failed`, avec une `TypeError`.
- Correction : « avec ou sans `ValueError` ».

**m2. lecon.mdx:9-18 : gestes incomplets par rapport aux « Ajouts en cours de chapitre ».**
- « Choisis un autre nom » ne dit pas de le changer dans `mkdir` **et** dans `cd`.
- La leçon ne dit pas de créer tous les fichiers dans ce dossier, de les enregistrer, puis de revenir dans le terminal Ubuntu où `.venv` est activé. « Enregistre » n'apparaît qu'à la ligne 132.
- Correction : reprendre `premier-test/lecon.mdx:55` et `:87`.

**m3. lecon.mdx:3 : Salif envoie ici 499 FCFA.** Les ajouts réservent ce prénom au client de la plainte des 21 000 FCFA. `lancer-pytest` et `parametrize` l'emploient aussi pour d'autres montants, donc à trancher pour tout le chapitre. Le plus simple ici est de changer de prénom.

**m4. lecon.mdx:295 : mini-exercice 1 sans commande de vérification.**
- Rejoué : A, B et D rouges, C vert, comme la solution.
- Correction : ajouter `python -m pytest test_quiz.py`. Prévenir que ce fichier garde trois tests rouges : un `python -m pytest` sans nom de fichier affichera donc des échecs ensuite.

**m5. lecon.mdx:279 : `re.escape` échappe aussi les espaces.**
- Relevé : `montant\ hors\ limites\ \(499\ FCFA\)`. Le doute est noté au journal mais absent de la leçon (défaut 4).
- Awa verra ces antislashs dans `Expected regex` si son test échoue.
- Correction : une phrase, « il en met aussi devant les espaces, sans effet sur la recherche ».

**m6. lecon.mdx:73 : alternative `assert False` écartée un peu vite.**
- Je l'ai testée : placée dans le `try`, elle fonctionne, car `except ValueError` n'attrape pas l'`AssertionError`.
- « Juste après l'appel » ne dit pas clairement que la ligne va dans le `try`. Placée après tout le bloc `try`/`except`, elle ferait échouer le test même quand l'erreur attendue arrive.
- Correction : « juste après l'appel, dans le `try` ».

**m7. lecon.mdx:86-90 : renvoi placé avant la liste.**
- `[^pytest-reference]` couvre l'attrape et les deux échecs (f1, f2). « Le rapport montre cette autre erreur » vient du relevé 09, pas de la source.
- Correction : poser le renvoi sur les cas 1 et 2. Laisser la fin du cas 3 comme une observation, montrée plus bas.

**m8. assets/pytest-raises-schema.svg : écart avec l'ajout « textes foncés sur des cases claires opaques ».**
- Les cases sont en `fill-opacity` de 0,10 à 0,14, donc transparentes, avec des textes de couleur moyenne.
- Contrastes calculés sur fond blanc : vert 3,17, rouge 4,14, gris 4,21, bleu 4,45. Tous sont sous 4,5.
- Correction : fonds clairs opaques et textes plus foncés, par exemple `#115e59`, `#991b1b`, `#334155`, `#1e40af`.
- Le contenu du schéma est juste : mêmes numéros et mêmes cas que le texte, alternative textuelle complète, texte de 14,4 px à 360 px de large.

**m9. docs/glossaire.md : l'entrée `pytest.raises` manque encore** (défaut 17).
- Celle proposée au journal convient (catégorie A).
- La définition du tableau `<Vocabulaire>` (ligne 388) omet « ou une de ses sous-classes », présent dans la version du journal. Aligner les deux.
- Les autres termes en gras signalés par le tableau sont de simples mises en relief.

**m10. sources.yaml : licence de `ruff-pt012` notée « inconnue ».** La page lue ne la donne pas et ma recherche web ne l'a pas confirmée. Aucun risque de copie : la leçon paraphrase.

## Ce qui a été vérifié

**Gestes rejoués** dans `/private/tmp/claude-501/s/905996829603/scratchpad/ch1/expert-pytest-raises/`, avec Python 3.14.8 et pytest 9.0.3. Toutes les sorties montrées sont conformes, aux durées près :

| Geste | Résultat |
| --- | --- |
| Appel direct, 499 | `FAILED … montant hors lim...` |
| `try`/`except` avec 500 | 1 passed |
| Exemple 1 | 2 passed |
| `MIN_AMOUNT = 50` | `DID NOT RAISE`, ligne 7, puis retour au vert |
| Exemple 2 sans `match`, avec `match`, corrigé | vert, rouge ligne 7, vert |
| `assert` placé après l'appel dans le bloc | vert, donc jamais lancé |
| `Exception` avec `compute_fees`, puis `ValueError` | vert, puis `NameError` |
| `LookupError` / `KeyError` | conforme dans les deux sens |
| Parenthèses, `re.escape`, morceau simple | rouge avec le conseil, vert, vert |
| Mini-exercice 2 | 2 passed |

- **Sources** : les citations des 8 lignes du tableau disent la même chose que les phrases, sauf M1 et m7. J'ai relu dans leur page f3, f6, f7, f8, f9, f10, f11 et f12. Les pages pytest sont bien en 9.0.x.
- **Contrôles** : `contenu.py --lecon 0.3 pytest-raises --executer` donne 0 bloquant et 0 alerte. `sources.py` donne 0 bloquant et 10 alertes, toutes sur le fil rouge ou des relevés.
- **Longueur** : environ 1 790 mots selon mon comptage. Il reste de la place pour les ajouts demandés.
- **Prérequis du 0.1** : `with` et context manager, `re.search`, métacaractères, groupes, `LookupError`/`KeyError`, `int("abc")` et attributs d'exception y sont bien enseignés. `re.escape` est nouveau, et la leçon l'explique.
- **Mini-exercices** : une seule réponse défendable par bloc. Le second fait écrire du code.
- **Périmètre, sécurité, interdits** : pas de `parametrize`, aucun chemin réel, aucune commande dangereuse.

## Non vérifié

- Le comportement sous Ubuntu/WSL (rejoué sur macOS). Le message `Command 'python' not found` de M2 vient des règles communes et de la leçon 2.
- La licence de la documentation de Ruff.
- L'affichage dans la plateforme : je n'ai regardé que le SVG seul, sur fond clair.
- La prononciation « rèï-ziz », plausible mais sans source.
