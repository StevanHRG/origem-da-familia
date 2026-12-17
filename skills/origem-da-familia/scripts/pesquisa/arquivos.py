# Busca em acervos e bibliotecas digitalizados que oferecem API gratuita sem chave, e imprime links de busca
# prontos para os acervos importantes que não têm API (abra-os com WebFetch ou no navegador).
#
# uso: python -I arquivos.py "Ribeirão Preto café 1900" ["Feltre emigrazione 1891" ...] [--n 8] [--only ia,europeana] [--links]
#
#   ia         Internet Archive: livros digitalizados, almanaques, relatórios de província, relatos de viagem, periódicos
#              (só textos e imagens; --todos inclui também vídeo e áudio)
#   europeana  Europeana, acervos de bibliotecas, arquivos e museus europeus (chave pública de demonstração)
#   --links    também imprime links de busca para acervos sem API ou que recusam scripts: Hemeroteca Digital,
#              Arquivo Nacional, IBGE, FamilySearch (catálogo por lugar), Antenati, DigitArq, PARES, ...
#              (abra com WebFetch ou no navegador; não tente contornar um site que recusa clientes automáticos)
#
# Busque com lugar + época + tema. Nunca inclua o nome de alguém da família.
import json, os, re, sys, time, urllib.parse, urllib.request

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

UA = {"User-Agent": "family-history-research/1.0 (personal, non-commercial)"}


def fetch(url, as_json=True):
    err = None
    for wait in (0, 5, 15):
        time.sleep(wait)
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40)
            return json.load(r) if as_json else r.read()
        except Exception as e:  # noqa: BLE001
            err = e
    print(f"   (falha na consulta: {err})")
    return None


def ia(q, n, todos=False):
    qq = q if todos else f"({q}) AND (mediatype:texts OR mediatype:image)"
    d = fetch("https://archive.org/advancedsearch.php?" + urllib.parse.urlencode(
        {"q": qq, "fl[]": ["identifier", "title", "date", "mediatype", "language", "creator"], "rows": n, "output": "json"}, doseq=True))
    for doc in ((d or {}).get("response") or {}).get("docs", []):
        yield (str(doc.get("date", ""))[:4], doc.get("title"), doc.get("mediatype"), doc.get("language"),
               "https://archive.org/details/" + doc["identifier"])


def europeana(q, n):
    d = fetch("https://api.europeana.eu/record/v2/search.json?" + urllib.parse.urlencode(
        {"wskey": "api2demo", "query": q, "rows": n, "profile": "minimal"}))
    for it in (d or {}).get("items", []):
        yield ((it.get("year") or [""])[0], (it.get("title") or [""])[0], it.get("type"), ",".join(it.get("language", [])[:2]),
               it.get("guid", "").split("?")[0])


# Links de busca. {q} é trocado pela busca; links sem {q} são a página de busca do acervo.
LINKS = {
    "Google Books": "https://www.google.com/search?tbm=bks&q={q}",
    "HathiTrust (texto completo)": "https://babel.hathitrust.org/cgi/ls?q1={q};anyall1=phrase;lmt=ft",
    "Wikimedia Commons": "https://commons.wikimedia.org/w/index.php?search={q}&title=Special:MediaSearch&type=image",
}
_extra = os.path.join(os.path.dirname(os.path.abspath(__file__)), "links_arquivos.json")
if os.path.exists(_extra):
    LINKS.update({x["label"]: x["url"] for x in json.load(open(_extra, encoding="utf-8"))})


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit('uso: python -I arquivos.py "busca" ["busca 2" ...] [--n 8] [--only ia,europeana] [--links]')
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    n = int(opt("--n", "8"))
    only = (opt("--only") or "ia,europeana").split(",")
    skip = {opt("--n"), opt("--only")}
    qs = [x for x in a if not x.startswith("--") and x not in skip]
    srcs = {"ia": ia, "europeana": europeana}
    for q in qs:
        print(f"=== {q}")
        for name in only:
            print(f" [{name}]")
            res = ia(q, n, "--todos" in a) if name == "ia" else srcs[name](q, n)
            for date_, title, kind, lang, url in res or []:
                title = re.sub(r"\s+", " ", str(title or ""))[:110]
                print(f"  - {date_ or '????'} | {title} | {kind or ''} | {lang or ''} | {url}")
            time.sleep(1)
        if "--links" in a:
            print(" [acervos sem API: abra com WebFetch ou no navegador]")
            for k, v in LINKS.items():
                print(f"  - {k}: {v.replace('{q}', urllib.parse.quote(q))}")


if __name__ == "__main__":
    main()
