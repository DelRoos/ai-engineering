from urllib.parse import urljoin

page = "https://koffi-kara-exemple.github.io/site-karite/index.html"

for link in ["prix.html", "/prix.html"]:
    print(link, "->", urljoin(page, link))
