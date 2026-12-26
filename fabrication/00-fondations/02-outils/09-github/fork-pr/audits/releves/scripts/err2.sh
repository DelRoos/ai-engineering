source "$(dirname "$0")/env.sh"
echo "=== ERR2a"
r cd \~/site-karite
r git switch page-points-de-vente
r git switch -c page-galerie
r 'echo "Photos du marché de Kara" > galerie.md'
r git add galerie.md
r git commit -m '"Ajoute la galerie photos du marché"'
echo "=== ERR2b"
r git log --oneline main..page-galerie
echo "=== ERR2c"
r git switch main
r git switch -c page-galerie-2
r git cherry-pick $(git rev-parse --short page-galerie)
r git log --oneline main..page-galerie-2
