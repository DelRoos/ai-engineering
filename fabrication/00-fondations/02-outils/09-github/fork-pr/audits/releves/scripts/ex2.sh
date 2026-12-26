source "$(dirname "$0")/env.sh"
echo "=== EX2a"
r cd \~/site-karite
r git switch main
r git pull
r git switch -c page-points-de-vente
r 'echo "# Points de vente" > points-de-vente.md'
r 'echo "" >> points-de-vente.md'
r 'echo "- Marché de Kara : le samedi, de 7 h à 13 h" >> points-de-vente.md'
r 'echo "- Boutique de Lomé : du lundi au vendredi" >> points-de-vente.md'
r git add points-de-vente.md
r git commit -m '"Ajoute la page des points de vente"'
echo "=== EX2b"
r git push -u origin page-points-de-vente
echo "=== EX2c"
r git status
