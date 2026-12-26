#!/usr/bin/env bash
# Relevés du QCM du chapitre 10. Usage : bash releve.sh <python>
# Tout tourne dans un dossier temporaire, sans réseau. Chemins remplacés par le filtre final.
PY="$1"
T="$(mktemp -d)"; T="$(cd "$T" && pwd -P)"
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
export GIT_AUTHOR_NAME="Awa" GIT_AUTHOR_EMAIL="awa@example.com"
export GIT_COMMITTER_NAME="Awa" GIT_COMMITTER_EMAIL="awa@example.com"
export PYTHONDONTWRITEBYTECODE=1
run() { printf '$ %s\n' "$*"; "$@"; printf '[code de sortie : %s]\n' "$?"; }
{
git --version; "$PY" -m pytest --version

echo "=== q145 : le script affiche une erreur mais finit avec 0"
mkdir "$T/q145"; cd "$T/q145"
cat > verifier.sh <<'S'
#!/usr/bin/env bash
if [[ ! -f "tarifs.md" ]]; then
  echo "ERREUR : tarifs.md manque."
fi
S
run bash verifier.sh

echo "=== q147 : fichier jamais enregistré dans un commit"
git init -q -b main "$T/q147"; cd "$T/q147"
echo "# Lignes" > index.md; git add index.md; git commit -q -m "Accueil"
echo "Ligne 4 : 6 h" > horaires.md
run cat horaires.md
run git status -s
git clone -q "$T/q147" "$T/q147-clone"; cd "$T/q147-clone"
echo "(dans un clone neuf)"; run cat horaires.md

echo "=== q153 : la variable n'a pas le nom que lit le script"
mkdir "$T/q153"; cd "$T/q153"
cat > pluie.sh <<'S'
#!/usr/bin/env bash
if [[ "$METEO_API_KEY" = "" ]]; then
  echo "Erreur : METEO_API_KEY est vide." >&2
  exit 1
fi
echo "Pluie relevée."
S
echo '(METEO_KEY="valeur-secrete-exemple")'; METEO_KEY="valeur-secrete-exemple" run bash pluie.sh
echo '(METEO_API_KEY="valeur-secrete-exemple")'; METEO_API_KEY="valeur-secrete-exemple" run bash pluie.sh

echo "=== q155 : ruff et pytest en échec tous les deux"
mkdir "$T/q155"; cd "$T/q155"
printf 'import json\n\n\ndef compute_fare(km):\n    return km * 100\n' > course.py
printf 'from course import compute_fare\n\n\ndef test_fare():\n    assert compute_fare(4) == 600\n' > test_course.py
run "$(dirname "$PY")/ruff" check --no-cache --output-format=concise
run "$PY" -m pytest -q -p no:cacheprovider

echo "=== q158 : aucun test trouvé"
mkdir -p "$T/q158/tests"; cd "$T/q158"
printf 'def compute_fare(km):\n    return 200 + km * 100\n' > course.py
printf 'from course import compute_fare\n\n\ndef test_fare():\n    assert compute_fare(4) == 600\n' > tests/verif_course.py
run "$PY" -m pytest -p no:cacheprovider
mv tests/verif_course.py tests/test_course.py
echo "(après mv tests/verif_course.py tests/test_course.py)"
run "$PY" -m pytest -p no:cacheprovider
} 2>&1 | sed -e "s#$T#/home/awa#g" -e "s#$(dirname "$PY")/##g"
rm -rf "$T"
