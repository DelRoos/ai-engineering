source "$(dirname "$0")/env.sh"
echo "=== ERR1a"
r cd \~/site-karite
r git switch main
r git switch -c page-prix
r 'echo "Beurre brut : 2 500 FCFA/kg" > prix.md'
r git add prix.md
r git commit -m '"Ajoute la page des prix"'
echo "=== ERR1b"
r git status
r git branch -a
echo "=== ERR1c"
r git push -u origin page-prix
r git status
