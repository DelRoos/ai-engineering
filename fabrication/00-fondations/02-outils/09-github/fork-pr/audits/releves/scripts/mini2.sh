source "$(dirname "$0")/env.sh"
echo "=== MINI2"
r cd \~/site-karite
r git switch main
r git pull
r git switch -c page-equipe
r "echo \"L’équipe de la coopérative de Kara\" > equipe.md"
r git add equipe.md
r git commit -m "\"Ajoute la page de l’équipe\""
r git log --oneline main..page-equipe
r git push -u origin page-equipe
