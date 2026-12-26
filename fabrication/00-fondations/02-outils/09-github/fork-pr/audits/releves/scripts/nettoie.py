import re, sys
brut = open(sys.argv[1], encoding="utf-8", errors="replace", newline="").read()
lignes = []
for l in brut.split("\n"):
    seg = [s for s in l.split("\r") if s.strip()]
    lignes.append(seg[-1].rstrip() if seg else "")
t = "\n".join(lignes).replace("^D", "")
t = re.sub(r"file://\S*/github/([a-z-]+)/site-karite\.git", r"git@github.com:\1/site-karite.git", t)
t = t.replace(sys.argv[2], "/home/awa")
print(t)
