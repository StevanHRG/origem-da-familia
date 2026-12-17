# Baixa as imagens escolhidas do Wikimedia Commons para o projeto de vídeo e registra autor, licença e página
# de cada uma (para os créditos na tela e no final do vídeo).
#
# uso: python -I commons_baixar.py pesquisa/imagens.tsv <projeto>/public/img <projeto>/src/data/credits.json
#   imagens.tsv: chave<TAB>File:Titulo.jpg   (uma imagem por linha; as chaves são as que o story.json usa)
# Baixa uma versão de 1800 px e acrescenta as entradas ao credits.json.
import html, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

UA = {"User-Agent": "family-history-research/1.0 (personal, non-commercial)"}


def strip(s):
    t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(s or ""))).strip()
    # o Commons às vezes repete o autor num elemento oculto ("Unknown author Unknown author")
    h = len(t) // 2
    return t[:h].strip() if len(t) % 2 == 1 and t[:h] == t[h + 1:] else t


def req(url, raw=False):
    for wait in (0, 8, 20, 40):
        time.sleep(wait)
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60)
            return r.read() if raw else json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
    raise SystemExit("limite de requisições do Commons atingido; espere alguns minutos")


if len(sys.argv) < 4:
    sys.exit("uso: python -I commons_baixar.py imagens.tsv <projeto>/public/img <projeto>/src/data/credits.json")
rows = [l.rstrip("\r\n").split("\t") for l in open(sys.argv[1], encoding="utf-8-sig") if l.strip() and not l.startswith("#")]
out = sys.argv[2]
os.makedirs(out, exist_ok=True)
credits = json.load(open(sys.argv[3], encoding="utf-8")) if os.path.exists(sys.argv[3]) else {}
for row in rows:
    if len(row) < 2:
        print("LINHA IGNORADA (esperado: chave<TAB>File:Titulo.jpg):", row)
        continue
    key, title = row[0].strip(), row[1].strip()
    d = req("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query", "format": "json", "titles": title, "prop": "imageinfo",
        "iiprop": "url|size|extmetadata|mime", "iiurlwidth": 1800}))
    p = next(iter(d["query"]["pages"].values()))
    if "imageinfo" not in p:
        print("NÃO ENCONTRADA", key, title)
        continue
    ii = p["imageinfo"][0]
    m = ii.get("extmetadata", {})
    src = ii.get("thumburl") or ii["url"]
    data = req(src, raw=True)
    ext = ".png" if src.lower().split("?")[0].endswith(".png") else ".jpg"
    open(os.path.join(out, key + ext), "wb").write(data)
    credits[key] = {"file": key + ext, "title": title, "author": strip(m.get("Artist", {}).get("value"))[:120],
                    "license": strip(m.get("LicenseShortName", {}).get("value")), "page": ii.get("descriptionurl"),
                    "w": ii.get("thumbwidth") or ii["width"], "h": ii.get("thumbheight") or ii["height"]}
    print(key, credits[key]["w"], credits[key]["h"], credits[key]["license"], "|", credits[key]["author"][:50], flush=True)
    time.sleep(2)
json.dump(credits, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
