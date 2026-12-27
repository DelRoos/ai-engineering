# Relecture expert : leçon 2.4 `monkeypatch` (27 décembre 2026)

**Verdict : aucun bloquant, 2 importants, 6 mineurs.** Tous les résultats annoncés sont vrais quel que soit le jour. Je n'ai modifié aucun fichier du dépôt.

Fichier relu : `fabrication/00-fondations/03-qualite/02-des-tests-utiles/monkeypatch/lecon.mdx` (« lecon » ci-dessous).

## Bloquant

Aucun.

## Important

**1. lecon:173-177 — Le refus de `date.today` est montré sans sa suite, et rien ne dit de ne pas le taper.**
- Preuve : j'ai rejoué `monkeypatch.setattr(date, "today", lambda: …)`. pytest affiche `1 failed, 1 error`, avec un `ERROR at teardown of test_today` en plus de l'échec. L'annulation échoue pour la même raison. Le relevé `audits/releves/06-date-today-refuse.txt` montre la même chose (`FE.`), mais la leçon n'en parle pas.
- Une lectrice qui essaie reçoit une longue trace interne de pytest (défaut 22 de `redaction.md`).
- Texte proposé, à la place des deux premières phrases : « Ce serait logique, mais Python refuse. Ne tape pas cette ligne, lis seulement le résultat. `monkeypatch.setattr(date, "today", …)` donne ce message (relevé le 27 décembre 2026) : »
- À ajouter après le bloc : « Si tu l'as essayée, pytest affiche aussi `ERROR at teardown` : il n'arrive pas non plus à annuler le changement. Retire la ligne, et tout redevient normal. »

**2. `docs/glossaire.md` — `mock` et `monkeypatch` sont absents.**
- Preuve : `grep` ne trouve aucune des deux entrées. Elles sont seulement proposées dans `journal.md`. Les deux termes sont en gras (lecon:114 et 122), donc défaut 17.
- Correction : ajouter les deux lignes du journal à l'assemblage. Elles sont justes, et la catégorie A est conforme à la fiche.
- L'entrée « dépendance » (glossaire:59) ne connaît que le sens « paquet ». Ajout proposé : « Au sens large, tout ce dont une fonction a besoin pour donner son résultat (date, réglage, autre fonction) (0.3) ».

## Mineur

**3. lecon:155 — « Le double doit s'appeler de la même façon » a deux sens.** On peut comprendre « porter le même nom », ce qui est faux et gênant dans une leçon sur les noms (défaut 16). Proposé : « Le double doit accepter les mêmes arguments que la vraie fonction : ici, aucun. »

**4. lecon:102 — Six jours sur sept, la lectrice voit du vert et peut croire qu'elle s'est trompée.** La phrase est vraie, mais elle ne dit pas quoi faire. Proposé : « Chez toi, le test est rouge si tu le lances un dimanche. Les autres jours, il est vert : c'est normal, continue. Le problème est là, même si tu ne le vois pas aujourd'hui. »

**5. lecon:225 — L'explication de `raising=False` et du `KeyError` n'a pas de renvoi.** Le fait f10 la prouve, et le journal l'indique. Ajouter `[^pytest-monkeypatch]` après « quand la variable est absente ».

**6. lecon:130 — « Les tests suivants resteraient bloqués » ne donne pas la limite.** L'effet dure le temps d'un lancement, car le fichier n'est pas modifié. Proposé : « Dans le même lancement, les tests suivants resteraient bloqués sur ton dimanche. »

**7. lecon:247 — « `builtins` est le module où Python range ses fonctions intégrées » n'a pas de renvoi.** Le fait est exact, mais aucun fait de `sources.yaml` ne le prouve. Ajouter une source, ou rappeler le module 0.1 : son chapitre 1 montre `Help on built-in function print in module builtins:`.

**8. lecon:110 — Phrase de 21 mots pour une limite de 20.** Proposé : « Une fonction a besoin de certaines choses pour donner son résultat. Chacune est une **dépendance** (*dependency*). »

## Ce que j'ai rejoué

Fichiers tirés du texte et lancés dans l'ordre, dans `/private/tmp/claude-501/s/905996829603/scratchpad/ch2/exp-monkeypatch/`, avec Python 3.14.8 et pytest 9.0.3. Pour les autres jours et heures, j'ai simulé l'horloge avec un petit plugin.

| Élément | Résultat |
| --- | --- |
| Exemple 1 | Rouge les dimanches 27 décembre et 3 janvier (`assert 110 == 220`), vert les six jours entre les deux |
| Exemple 2 | `2 passed` le vrai dimanche et à 4 dates simulées |
| `agency` | `2 passed`, que `AGENCY` existe déjà ou non. Sans `raising=False`, `KeyError: 'AGENCY'` seulement si elle est absente |
| `input` | `1 passed`, sans question posée |
| `kiosk`, mauvais module | Rouge aux 3 dates essayées. Le 20 décembre est passé, donc le piège se voit toujours |
| `kiosk`, corrigé | Vert le 27 et le 30 décembre |
| Date au lieu d'une fonction ; `get_todai` | Messages identiques à la leçon |
| Mini-exercice 1 | Vert avec et sans le bug. Le test de l'exemple 2 donne `assert 220 == 110` avec `fee // 1` |
| Mini-exercice 2 | `4 passed` à l'heure réelle et à 7 heures simulées (00:10 à 23:00). En visant `clock`, 2 rouges sur 4 à chacune de ces 7 heures |
| Affectation directe | Non annulée : le test suivant garde le double |
| Dossier final entier | `10 passed` |

## Autres contrôles sans défaut

- **Citations** : les 14 se retrouvent dans `fabrication/pages/`, à la bonne URL. Les phrases sourcées ne dépassent pas leur citation. `sources.py` : 0 bloquant, 7 alertes ; je n'ai lu que la fin de sa sortie.
- **Longueur** : environ 1 730 mots.
- **Schéma** : juste, lisible et accordé au texte.
- **Acquis** : `lambda` sans paramètre, `os.getenv`, `isoformat`, `date.today`, `datetime.now` et la comparaison enchaînée sont bien vus au module 0.1.
- **Périmètre** : aucun empiètement repéré. Aucune autre leçon du chapitre ne parle de `monkeypatch`.
- **Sécurité, licences** : rien à signaler.
- **MDX** : `contenu.py` ne signale que le front matter et les sections de chapitre manquants, normal pour une leçon isolée. Il compte aussi 2 `<Erreur>` pour 3 attendues : à vérifier sur le chapitre assemblé.

## Non vérifié

- Le comportement sous Ubuntu/WSL et avec Python 3.11 à 3.13 : tout a été rejoué sous macOS.
- Les autres jours et heures sur une vraie horloge : ils sont simulés.
- Le rendu MDX et le schéma dans la plateforme : j'ai seulement regardé le SVG converti en image.
- Les pages en ligne : j'ai comparé aux copies locales, sans les rouvrir.
- Les prononciations proposées au glossaire.
