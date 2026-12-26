source "$(dirname "$0")/env.sh"
K=\~/kara-branches-distantes
copie() { rm -rf "$HOME/$1"; cp -R "$HOME/kara-branches-distantes" "$HOME/$1"; for d in koffi aicha; do git -C "$HOME/$1/$d" remote set-url origin "$HOME/$1/github.git"; done; }
echo "=== SETUP"
r cd \~
r mkdir kara-branches-distantes
r cd kara-branches-distantes
r git init --bare -b main github.git
r git init -b main koffi
r cd koffi
koffi
r 'echo "# Coopérative de karité de Kara" > README.md'
r git add README.md
r git commit -m '"Accueil du site de la coopérative"'
r git remote add origin \~/kara-branches-distantes/github.git
r git push -u origin main
r cd ..
r git clone github.git aicha
cd aicha; aicha; cd ..
echo "=== EX1a (Aicha pousse)"
r cd \~/kara-branches-distantes/aicha
r 'echo "Marché de Kara : samedi, de 7 h à 13 h" > horaires.md'
r git add horaires.md
r git commit -m '"Horaires du marché"'
r git push
echo "=== EX1b (Koffi)"
r cd \~/kara-branches-distantes/koffi
r git status
r git fetch
r git status
r git log --oneline main..origin/main
r cat horaires.md
r git merge origin/main
r cat horaires.md
echo "=== EX2a (Aicha branche)"
r cd \~/kara-branches-distantes/aicha
r git switch -c page-recettes
r 'echo "Recette du beurre de karité fouetté" > recettes.md'
r git add recettes.md
r git commit -m '"Page des recettes"'
r git push -u origin page-recettes
echo "=== ERR1 (copie : Koffi sans fetch)"
copie err1
r cd \~/err1/koffi
r git switch page-recettes
r git branch -a
echo "=== EX2b (Koffi)"
r cd \~/kara-branches-distantes/koffi
r git fetch
r git branch -r
r git switch page-recettes
r git branch -vv
echo "=== EX3a (Aicha fusionne et supprime)"
r cd \~/kara-branches-distantes/aicha
r git switch main
r git merge page-recettes
r git push
r git status
r git fetch
r git log --oneline origin/main..origin/page-recettes
r git push origin --delete page-recettes
r git branch -d page-recettes
r git branch -a
echo "=== EX3b (Koffi nettoie)"
r cd \~/kara-branches-distantes/koffi
r git branch -a
r git fetch --prune
r git branch -vv
r git switch main
r git pull
r git branch -d page-recettes
r git branch -a
echo "=== ERR2 (copie : push sans -u)"
copie err2
r cd \~/err2/aicha
r git switch -c page-galerie
r 'echo "Photos du marché de Kara" > galerie.md'
r git add galerie.md
r git commit -m '"Galerie photos du marché"'
r git push
r git push -u origin page-galerie
r git push
echo "=== MINI2 (Koffi page-contact, Aicha la recupere)"
r cd \~/kara-branches-distantes/koffi
r git switch -c page-contact
r 'echo "Contact : cooperative-kara@example.com" > contact.md'
r git add contact.md
r git commit -m '"Page de contact"'
r git push -u origin page-contact
r cd \~/kara-branches-distantes/aicha
r git fetch
r git switch page-contact
r git branch -vv
echo "=== MINI1 (copie : divergence)"
copie mini1
r cd \~/mini1/koffi
r git switch main
r 'echo "Beurre brut : 2 500 FCFA/kg" > catalogue.md'
r git add catalogue.md
r git commit -m '"Catalogue des produits"'
r cd \~/mini1/aicha
r git switch main
r 'echo "Savon au karité : 800 FCFA" > savon.md'
r git add savon.md
r git commit -m '"Page du savon"'
r 'echo "Pommade au karité : 1 500 FCFA" > pommade.md'
r git add pommade.md
r git commit -m '"Page de la pommade"'
r git push
r cd \~/mini1/koffi
r git status
r git fetch
r git status
r git branch -vv
r GIT_EDITOR=true git merge origin/main
r git push
r git status
echo "=== FIN"
r git --version
