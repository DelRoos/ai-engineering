source "$(dirname "$0")/env.sh"
cd /
echo "=== EX2a"
r cd \~/kara-reflog
aicha
r git switch -c page-galerie
r 'echo "Photos du marché de Kara" > galerie.md'
r git add galerie.md
r git commit -m '"Galerie photos du marché"'
r git switch main
r git branch -d page-galerie
r git status
r git branch -D page-galerie
r git branch
echo "=== EX2b"
r git reflog -3
r git reflog show page-galerie
r ls .git/logs/refs/heads
echo "=== EX2c"
H=$(git rev-parse --short HEAD@{1})
r git branch page-galerie $H
r git log --oneline -2 page-galerie
r git branch
