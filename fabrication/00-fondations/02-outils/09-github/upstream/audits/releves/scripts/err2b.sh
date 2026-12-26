. "$(dirname "$0")/env.sh"
echo "### ERR2B (commit déjà poussé sur le main du fork)"
cd ~/site-karite
r git switch main
echo "Prix de gros : à venir" > gros.md
git add gros.md; git commit -q -m "Prix de gros"
r git push origin main
cd $S/pc-koffi/site-karite
echo "Livraison à Lomé : sur commande" > livraison.md
git add livraison.md; git commit -q -m "Livraison à Lomé"
git push -q origin main 2>&1
cd ~/site-karite
r git fetch upstream
r git status
echo "$ git merge --ff-only upstream/main"; git merge --ff-only upstream/main; c=$?; echo "$ echo \$?"; echo $c
r git merge upstream/main
r git push origin main
r git log --oneline --graph -4
echo "### ERR2B-suite (mise à jour suivante)"
cd $S/pc-koffi/site-karite
echo "Marché de Kara : samedi et mercredi" > horaires.md
git add horaires.md; git commit -q -m "Marché aussi le mercredi"
git push -q origin main 2>&1
cd ~/site-karite
r git fetch upstream
echo "$ git merge --ff-only upstream/main"; git merge --ff-only upstream/main 2>&1 | tail -1
r git merge upstream/main
