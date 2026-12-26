cd ~/kara-fusionner
git switch -c page-tarifs
echo "Livraison à Kara : 1 000 FCFA" > tarifs.md
git add tarifs.md
git commit -m "Ajout des tarifs de livraison"
git switch main
git merge page-tarifs -m "Fusion de la branche page-tarifs"
