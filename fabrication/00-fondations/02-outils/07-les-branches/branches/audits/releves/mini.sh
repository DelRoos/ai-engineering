git branch test-photos
git branch
git log --oneline --decorate -1
git branch -d test-photos
git switch -c page-tarif
echo "Savon au karité : 500 FCFA" > tarifs.md
git add tarifs.md
git commit -m "Ajout de la page tarifs"
git switch main
git branch -m page-tarif page-tarifs
git branch -d page-tarifs
git log --oneline main..page-tarifs
git branch -D page-tarifs
