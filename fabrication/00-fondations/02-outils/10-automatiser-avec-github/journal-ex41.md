# Exercice 0.2-ex41 — Publier un site et protéger ses secrets

Rédigé le 26 décembre 2026, d'après `consignes-exercices.md` (chapitres 8, 9 et 10). Python et PyYAML,
sans Git ni réseau. Dossier : `00-fondations/02-outils/exercices/41-publier-et-proteger/`.
Leçons entraînées : `github-pages`, `proteger-depot`.

## Fonctions

- `build_pages_url(account, repository) -> str` : adresse du site ; cas `<compte>.github.io` sans nom de
  dépôt ni `/` final (forme de la leçon) ; compte en minuscules ; `ValueError` si un nom est vide.
- `has_entry_page(files, source) -> bool` : chemins exacts, source `/` ou `/docs`, sinon `ValueError`.
  Une liste de chemins, et non un vrai dossier : sur Windows et macOS, le disque confond `Index.html` et
  `index.html`, et le test de la casse y serait faux.
- `find_plain_secrets(workflow_text) -> list[tuple[str, str, str]]` : `(job, step, variable)`, jamais la valeur.
- `load_workflow(text)` : fournie dans le starter (`yaml.safe_load`, puis `True` → `on`).

## Tests (47 cas, 14 fonctions)

| Tests | Ce qu'ils attrapent |
| --- | --- |
| site de projet, compte en minuscules | `/` final oublié, dépôt passé en minuscules |
| site du compte, dépôt qui ressemble | comparaison sans `lower()`, `endswith(".github.io")` au lieu du nom entier |
| nom vide, source inconnue | `ValueError` absente |
| page au premier niveau (3 noms × 2 sources) | un nom oublié, préfixe `docs/` oublié |
| mauvais niveau, mauvais nom | `endswith`, `in` sur le texte, casse ignorée |
| variable sensible, variable ordinaire | mot cherché dans tout le nom (`MONKEY_NAME`), casse |
| secret lu, valeur qui n'est pas une lecture | un seul bout vérifié, `secrets.` oublié, texte autour, espaces |
| nombre, valeur vide | `str()` oublié, `None` devenu `"None"` |
| workflow complet | un seul job ou step lu, position à partir de 0, `env:` vide, job sans `steps:`, clé `on` |

## Contrôles lancés

- Solution : 47 réussis en 0,26 s (1,1 s avec le lancement de Python).
- Starter par `check.py` : 47 échecs en 0,76 s, trois messages « À toi de jouer », aucun test déjà vert.
- `ruff check` : vert. `conftest.py` est la copie exacte du modèle.
- Mutants, joués dans un dossier temporaire avec les fonctions de `check.py` (pas `--production`) :
  32 sur 32 tués ; 48 réponses bidon sur 48 refusées. Aucune fuite de solution ni secret signalé.
- Exemples de l'énoncé rejoués sur la solution : sorties identiques.

## Choix et doutes

- Limites écrites dans l'énoncé : seul l'`env:` des steps est lu, pas `run:` ni l'`env:` du job.
- `${{ github.token }}` serait signalé, bien que légitime : la règle n'accepte que `secrets`. Non testé.
- `${{ secrets.X || 'valeur' }}` passerait pour correct. Non testé, trop rare à ce niveau.
- Un dépôt nommé `<Compte>.github.io` avec des majuscules n'est pas testé : la doc demande des minuscules
  sans dire ce qui arrive sinon.
- Espaces facultatives dans `${{secrets.X}}` : absent des leçons, mais la page `06ebd00162b78a75` de GitHub
  (« Automating Dependabot with GitHub Actions ») écrit `${{secrets.GITHUB_TOKEN}}`. L'énoncé l'explique.
