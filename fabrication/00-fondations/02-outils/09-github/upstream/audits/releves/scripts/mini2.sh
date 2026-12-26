. "$(dirname "$0")/env.sh"
echo "### MINI2"
cd $S/pc-koffi/site-karite
echo "Galerie : photos du marché" > galerie.md
git add galerie.md; git commit -q -m "Galerie photos du marché"
git push -q origin main 2>&1
cd ~/site-karite
r git switch page-contact
echo "Téléphone : à compléter" > contact.md
r git status
r git add contact.md
r 'git commit -m "Brouillon de la page contact"'
r git switch main
r git fetch upstream
r git merge --ff-only upstream/main
r git push origin main
r git switch page-contact
echo "$ git remote add upstream $KOFFI_URL"; git remote add upstream $KOFFI_URL; c=$?; echo "$ echo \$?"; echo $c
