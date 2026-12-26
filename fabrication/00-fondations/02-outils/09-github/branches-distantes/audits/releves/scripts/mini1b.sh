source "$(dirname "$0")/env.sh"
copie() { rm -rf "$HOME/$1"; cp -R "$HOME/kara-branches-distantes" "$HOME/$1"; for d in koffi aicha; do git -C "$HOME/$1/$d" remote set-url origin "$HOME/$1/github.git"; done; }
echo "=== MINI1b (copie : divergence, réponse avec git pull --no-rebase comme en 9.3)"
copie mini1b
cd ~/mini1b/koffi; git switch -q main
echo "Beurre brut : 2 500 FCFA/kg" > catalogue.md; git add catalogue.md; git commit -q -m "Catalogue des produits"
cd ~/mini1b/aicha; git switch -q main
echo "Savon au karité : 800 FCFA" > savon.md; git add savon.md; git commit -q -m "Page du savon"
echo "Pommade au karité : 1 500 FCFA" > pommade.md; git add pommade.md; git commit -q -m "Page de la pommade"
git push -q 2>&1
r cd \~/mini1b/koffi
r git status
r git fetch
r git status
r git pull
r GIT_EDITOR=true git pull --no-rebase
r git push
r git status
echo "=== MINI1c (copie : avec pull.rebase false, comme en 9.3)"
copie mini1c
cd ~/mini1c/koffi; git switch -q main
echo "Beurre brut : 2 500 FCFA/kg" > catalogue.md; git add catalogue.md; git commit -q -m "Catalogue des produits"
cd ~/mini1c/aicha; git switch -q main
echo "Savon au karité : 800 FCFA" > savon.md; git add savon.md; git commit -q -m "Page du savon"
git push -q 2>&1
r cd \~/mini1c/koffi
r git config pull.rebase false
r GIT_EDITOR=true git pull
r git status
