# Relecture expert : `0.3/pourquoi-tester` (27 décembre 2026)

Fichier relu : `fabrication/00-fondations/03-qualite/01-tester-avec-pytest/pourquoi-tester/lecon.mdx` (non modifié). « l. » = ligne de ce fichier.

**Verdict : aucun bloquant, 4 majeurs, 9 mineurs.** Code, sorties et chiffres sont justes. Les majeurs portent sur une phrase trop forte (Horizon), un geste manquant, le glossaire et la suite avec la leçon 2.

## Bloquants

Aucun.

## Majeurs

- **[majeur] lecon.mdx:199 — « Des tests auraient-ils suffi à l'éviter ? Rien ne permet de le dire. »**
  - Défaut : affirmation absolue et sans source (défauts 3 et 10 de `redaction.md`).
  - Preuve : la page lue (`fabrication/pages/e5c51fe88fdbbad8.txt`, l. 14-21) ne parle pas de tests. Elle cite parmi les thèmes de l'enquête « the extent of known errors in the Horizon system » et ce que les dirigeants de la Poste et de Fujitsu savaient, « and when ». La question des défauts connus est donc examinée, alors que la leçon laisse croire que rien n'existe à ce sujet.
  - Correction : limiter la phrase à ce qu'on a lu. Par exemple : « Des tests auraient-ils suffi à l'éviter ? Le résumé que nous avons lu ne le dit pas. Le logiciel n'est d'ailleurs pas seul en cause : l'enquête examine aussi… »

- **[majeur] lecon.mdx:17-29 — il manque le geste pour ouvrir le dossier dans l'éditeur.**
  - Défaut : après `cd`, la leçon dit « Crée le fichier `fees.py` dans ce dossier » sans dire comment. Awa peut créer le fichier ailleurs et tomber sur le `ModuleNotFoundError` de la l. 211.
  - Preuve : la leçon 2 (`premier-test/lecon.mdx`) donne `code .` et l'explique ; la leçon 1, lue avant, ne le fait pas.
  - Correction : ajouter `code .` au bloc bash et reprendre la phrase de la leçon 2. Rappeler d'enregistrer avant le premier lancement (« enregistre » n'apparaît qu'à la l. 168).

- **[majeur] lecon.mdx:76, 140, 304, 306 — deux termes en gras absents de `docs/glossaire.md` : « test automatique » et « régression ».**
  - Preuve : `grep` sur le glossaire. Les deux entrées ne sont que proposées dans `journal.md`.
  - « test automatique » fait doublon. L'entrée « test (le) » (l. 496, module 0.3) dit déjà « Code qui vérifie automatiquement qu'un autre code fait ce qu'il doit faire ». Correction : compléter cette entrée (« se dit aussi : test automatique, *automated test* ») plutôt que d'en créer une seconde.
  - « régression » a un second sens, dès l'étape 0 : la fiche 0.6 et `docs/programme.md` (TP 0.6) emploient « régression logistique ». Correction : entrée à deux sens numérotés, sur le modèle de « label ». Une phrase dans la leçon suffit : « En machine learning, le mot a un autre sens, que tu verras plus tard. »

- **[majeur] Raccord avec la leçon 2 — les deux leçons se contredisent (défaut 27). À corriger dans `premier-test`, pas ici.**
  - Leçon 1 : le client est Salif, et Mireille a déjà un script rejouable, `check_fees.py`.
  - Leçon 2, l. 3 à 5 : c'est « une cliente », et Mireille « veut une vérification écrite une fois », comme si le script n'existait pas. « La cliente » revient aux l. 130, 151 et 167.
  - Correction : reprendre Salif dans la leçon 2, et partir du script de la leçon 1 en disant ce que pytest apporte de plus.

## Mineurs

- **lecon.mdx:70 — le chiffre est juste, mais le « pourquoi » manque.**
  - Mesure : les 296 montants faux sont tous des multiples de 1 000. Il y en a donc 296 sur 500 multiples de 1 000 (59 %), et aucun sur les autres multiples de 500. Sur les 499 501 montants entiers de 500 à 500 000, on retrouve ces 296 et rien d'autre.
  - Raison : le bug n'apparaît que si le résultat exact est un entier. Sinon, `math.ceil` monte de toute façon au bon franc.
  - Correction : ajouter une ou deux phrases, par exemple : « Tous sont des multiples de 1 000 : le résultat exact y est un nombre entier, et le petit excès suffit à le faire monter. » Cela explique aussi pourquoi 15 300 passe.

- **lecon.mdx:290 — sortie sans date** (règle commune 4). `tableau-faits.md` ne la signale pas. La sortie est exacte et je l'ai rejouée, mais elle est absente de `audits/releves/releve-2026-12-27.txt`. Ajouter « Sortie relevée le 27 décembre 2026 : » et compléter le relevé.

- **lecon.mdx:223 — l'état de départ du mini-exercice 1 n'est dit que dans la solution (l. 233).** Si Awa a gardé `round`, 7 000 donne 77 et aucun nouveau montant n'est faux. Mettre dans la consigne : « Vérifie que `fees.py` contient bien `math.ceil`. » De plus, « Quels nouveaux montants sont faux ? » laisse attendre plusieurs réponses alors qu'il y en a une. Préférer « Y a-t-il de nouveaux montants faux ? Lesquels ? »

- **lecon.mdx:138 — « Au dixième contrôle, elle saute un montant ou lit trop vite. »** C'est une déduction écrite comme un fait certain. Écrire « elle peut sauter un montant ou lire trop vite ».

- **lecon.mdx:25 — « choisis un autre nom »** ne dit pas de changer aussi le nom dans la commande `cd`. L'ajouter.

- **lecon.mdx:296 — la correction `<= 20` n'a pas de sortie.** J'obtiens `OK : 12 kg -> 0`, `OK : 20 kg -> 0`, `OK : 25 kg -> 1000` (espaces d'alignement omis ici). Ajouter « Tu dois voir trois lignes `OK` ».

- **lecon.mdx:197 — aucune date pour Horizon.** Ajouter une date tirée de la source, comme « résumé officiel publié en juillet 2025 » (date présente dans l'URL).

- **lecon.mdx:317 — titre raccourci.** La leçon écrit « Summary of the Inquiry, Volume 1 ». La page porte « Summary of the Inquiry / Volume 1 of the Post Office Horizon IT Inquiry's final report ». Reprendre le titre complet, comme dans `sources.yaml`.

- **assets/pourquoi-tester-schema.svg — contraste faible sur fond sombre.** Rendu à 360 px sur `#0f172a` : les textes `#2563eb` (« Le code », « Obtenu ») et `#b45309` (« Différents : ERREUR ») sont nettement moins lisibles que sur fond blanc. Prendre `#3b82f6` et `#d97706`, déjà utilisés pour les bordures, puis revérifier sur fond clair.

## Ce que j'ai vérifié et qui est juste

**Gestes rejoués** (Python 3.14.8, dossier neuf, code extrait de la leçon) :

| Geste | Résultat |
| --- | --- |
| Exemple 1 | 220 et 232, conforme |
| Calculs intermédiaires | `231.00000000000003` et `220.0`, conformes |
| Exemple 2, exemple 3 avec `round`, retour à `math.ceil` | conformes, ligne à ligne |
| Comptage | 1 000 montants, 296 à +1, aucun en moins (contre `Fraction`) |
| « presque 500 000 » montants (l. 181) | 499 501, juste |
| Mini-exercices 1 et 2 | sorties et calculs à la main conformes |
| `ModuleNotFoundError` | dernière ligne conforme, sans `fees.py` et avec `Fees.py` |

**Horizon.**
- « Des centaines », « accusés à tort de vol et de fraude » et « à cause de défauts » correspondent à la citation, ni plus ni moins. « Employés et gérants » couvre « postmasters, managers and assistants ».
- Le présent « examine » est adapté : d'après ma recherche web du 27 décembre 2026, je n'ai trouvé aucune trace d'un volume 2 publié.
- Le ton est respectueux : aucun nom, aucun détail sur les suicides ou la prison, et le choix est motivé au journal.

**Autres sources.** J'ai retrouvé dans les pages lues les citations Django, DORA, IBM, Dijkstra, Python et Horizon. Les phrases de la leçon gardent leurs nuances (« peut souvent », « en général », « jusqu'à un certain point »).

**Schéma.** Il est juste, accordé au texte (chemin en pointillés, 232 contre 231), lisible à 360 px sur fond clair, et son texte alternatif est complet.

**Prérequis.** `math.ceil`, `python -c`, le déballage dans `for` et « test unitaire » sont bien dans le module 0.1.

**Conformité.**
- `contenu.py --lecon 0.3 pourquoi-tester --executer` : 0 bloquant, 0 alerte.
- `sources.py` : 0 bloquant, 22 alertes. Ce sont des calculs du fil rouge ou des mesures datées, donc des faux positifs.
- Environ 1 890 mots selon mon comptage : la marge est d'environ 100 mots pour les ajouts.
- Aucune phrase de plus de 20 mots. Périmètre respecté : pas de pytest ni d'`assert`, correction annoncée mais pas donnée.

## Non vérifié

- Les citations de *Software Engineering at Google* (f1 à f6) : je les ai comparées à la leçon par `tableau-faits.md` et `sources.yaml`, sans rouvrir le texte de la page.
- `source`, `mkdir` et `cd` sous Ubuntu (WSL) : tout a été rejoué sous macOS.
- Le rendu dans la plateforme (`visuel.py` non lancé) : le schéma a été regardé en PNG seulement.
- La licence de la documentation Django, notée « inconnue » dans `sources.yaml`.
- L'absence de volume 2 repose sur des résultats de recherche ; je n'ai pas ouvert la page des publications de l'enquête.

Sources web : [résumé du volume 1](https://www.postofficehorizoninquiry.org.uk/sites/default/files/2025-07/Post_Office_Horizon_Inquiry_Volume_1_Rapid_Read.pdf), [publications de l'enquête](https://www.postofficehorizoninquiry.org.uk/publications), [FAQ de la Poste britannique](https://corporate.postoffice.co.uk/cy/about/frequently-asked-questions/horizon-inquiry).
