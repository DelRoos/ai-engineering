D=<dossier-temporaire>
export HOME=$D/home3 GIT_CONFIG_GLOBAL=$D/gitconfig GIT_CONFIG_NOSYSTEM=1 LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8 TZ=Africa/Lome
r() { echo "$ $*"; eval "$@"; }
git --version; date; mkdir -p ~; cd ~; N=essai-$$; git init -q --bare -b main $N.git; git init -q -b main $N; cd $N
git config user.name "Koffi Mensah"; git config user.email koffi@example.com
echo "# Coopérative de karité de Kara" > index.md; echo "Beurre de karité : 2 500 FCFA le pot" > catalogue.md
mkdir -p .github/workflows; W=.github/workflows/verifier-site.yml
printf 'steps:\n      - name: Vérifier la page\n        run: cat index.md\n' > $W
git add .; git commit -qm "Départ"; git remote add origin ../$N.git; git push -q -u origin main
printf '      - name: Vérifier le prix du beurre\n        run: grep "2 500 FCFA" catalogue.md\n' >> $W
r git add $W; r 'git commit -m "Contrôle du prix du beurre"'; git push -q
echo "=== essai 25 000"
echo "Beurre de karité : 25 000 FCFA le pot" > catalogue.md
r git status -s; echo '$ grep "2 500 FCFA" catalogue.md'; grep "2 500 FCFA" catalogue.md; echo "code $?"
r git restore catalogue.md; r cat catalogue.md; r git status
echo "=== après la ligne ajoutée par la leçon 3"
echo "Savon : 900 FCFA" >> catalogue.md; r 'grep "2 500 FCFA" catalogue.md'; echo "code $?"
