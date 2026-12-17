# Procura imagens de licença livre no Wikimedia Commons (mostra tamanho, licença, autor e data de cada uma).
# uso: python -I commons_buscar.py limite "busca 1" "busca 2" ...
#   ex.: python -I commons_buscar.py 8 "Hospedaria de Imigrantes São Paulo" "Porto de Santos 1900"
# Educado com o servidor: pausa entre buscas e tenta de novo quando recebe 429 (limite de requisições).
# As buscas levam lugar, época e tema; nunca o nome de uma pessoa.
import html, json, re, sys, time, urllib.error, urllib.parse, urllib.request

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

UA = {"User-Agent": "family-history-research/1.0 (personal, non-commercial)"}
if len(sys.argv) < 3:
    sys.exit('uso: python -I commons_buscar.py limite "busca 1" ["busca 2" ...]')
n = int(sys.argv[1])
qs = sys.argv[2:]
strip = lambda s: re.sub(r"<[^>]+>", "", html.unescape(s or "")).strip()[:80]


def get(url):
    for wait in (0, 8, 20, 40):
        time.sleep(wait)
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
    raise SystemExit("limite de requisições do Commons atingido; espere alguns minutos")


for q in qs:
    print("===", q, flush=True)
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query", "format": "json", "generator": "search", "gsrsearch": q if "filetype:" in q else q + " filetype:bitmap", "gsrnamespace": 6,
        "gsrlimit": n, "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": 1600})
    d = get(url)
    for p in sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0)):
        ii = p["imageinfo"][0]
        m = ii.get("extmetadata", {})
        print(f'{p["title"][5:85]} | {ii["width"]}x{ii["height"]} | {strip(m.get("LicenseShortName", {}).get("value"))} | '
              f'{strip(m.get("Artist", {}).get("value"))[:40]} | {strip(m.get("DateTimeOriginal", {}).get("value"))[:20]}', flush=True)
    time.sleep(3)
