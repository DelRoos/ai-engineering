D=<dossier-temporaire>
export HOME=$D/home GIT_CONFIG_GLOBAL=$D/gitconfig GIT_CONFIG_NOSYSTEM=1 LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8 TZ=Africa/Lome
r() { echo "$ $*"; eval "$@"; }
git --version; date
cd ~
r git init -b main kara-github-actions
r cd kara-github-actions
git config user.name "Koffi Mensah"; git config user.email koffi@example.com
r 'echo "# Coopérative de karité de Kara" > index.md'
r 'echo "Beurre de karité : 2 500 FCFA le pot" > catalogue.md'
r git add index.md catalogue.md
r 'git commit -m "Pages du site de la coopérative"'
echo "=== exemple 1"
r mkdir -p .github/workflows
cat > .github/workflows/verifier-site.yml <<'Y'
name: Vérifier le site
on: push

jobs:
  verifier:
    runs-on: ubuntu-latest
    steps:
      - name: Récupérer le dépôt
        uses: actions/checkout@v7
      - name: Vérifier la page d'accueil
        run: cat index.md
Y
r cat index.md
r 'echo $?'; 
r git add .github/workflows/verifier-site.yml
r 'git commit -m "Contrôle automatique de la page d’accueil"'
echo "=== exemple 2"
r mv index.md accueil.md
r git add index.md accueil.md
r 'git commit -m "Renomme la page d’accueil"'
echo '$ cat index.md'; cat index.md; echo "code: $?"
r git revert --no-edit HEAD
r cat index.md
echo "=== mini-exercice 2"
r 'grep "2 500 FCFA" catalogue.md'; 
echo '$ grep "2 500 FCFA" catalogue.md ; echo $?'; grep "2 500 FCFA" catalogue.md; echo $?
r "sed -i.bak 's/2 500/25 000/' catalogue.md"
echo '$ grep "2 500 FCFA" catalogue.md ; echo $?'; grep "2 500 FCFA" catalogue.md; echo $?
rm catalogue.md.bak; git restore catalogue.md
echo "=== tabulation"
printf 'jobs:\n\tverifier:\n' > ../tab.yml
r "grep -n \$'\t' ../tab.yml"
echo '$ grep (fichier correct)'; grep -n $'\t' .github/workflows/verifier-site.yml; echo $?
echo "=== sans checkout : dossier vide"
cd ~/vide; echo '$ cat index.md ; echo $?'; cat index.md; echo $?
