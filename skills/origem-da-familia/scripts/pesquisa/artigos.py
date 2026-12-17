# Procura literatura acadêmica (artigos, teses, capítulos) sobre um lugar e uma época.
# O OpenAlex indexa quase tudo o que tem DOI, inclusive boa parte da SciELO e das revistas brasileiras;
# o Crossref pega o que o OpenAlex deixa passar; a BDTD (IBICT) reúne as teses e dissertações brasileiras,
# onde está muita história local. Os três são gratuitos e não pedem chave.
#
# uso: python -I artigos.py "Ribeirão Preto imigração italiana café" ["Quixadá seca 1915" ...] [--n 8] [--from 1990] [--oa] [--sem-bdtd]
#   --oa        só resultados com texto completo aberto (só OpenAlex)
#   --sem-bdtd  não consultar a BDTD (útil para lugares fora do Brasil)
#
# Busque com lugar + tema + época, nunca com o nome de alguém da família.
import json, os, sys, time, urllib.parse, urllib.request

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

UA = {"User-Agent": "family-history-research/1.0 (personal, non-commercial)"}


def get(url):
    err = None
    for wait in (0, 5, 15):
        time.sleep(wait)
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40))
        except Exception as e:  # noqa: BLE001
            err = e
    print(f"   (falha na consulta: {err})")
    if "429" in str(err) and "openalex" in url:
        print("   (limite diário compartilhado do OpenAlex: defina OPENALEX_API_KEY com uma chave gratuita de openalex.org; os outros resultados seguem abaixo)")
    return {}


def openalex(q, n, since, oa):
    flt = [f"from_publication_date:{since}-01-01"] if since else []
    if oa:
        flt.append("is_oa:true")
    p = {"search": q, "per_page": n, "select": "id,doi,title,publication_year,primary_location,open_access,cited_by_count,authorships,language,type"}
    if flt:
        p["filter"] = ",".join(flt)
    if os.environ.get("OPENALEX_API_KEY"):  # opcional: uma chave própria do usuário aumenta o limite diário
        p["api_key"] = os.environ["OPENALEX_API_KEY"]
    # o OpenAlex rejeita vírgulas e dois-pontos codificados em select/filter
    d = get("https://api.openalex.org/works?" + urllib.parse.urlencode(p, safe=",:"))
    out = []
    for w in d.get("results", []):
        src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name")
        out.append({
            "title": w.get("title"), "year": w.get("publication_year"), "venue": src, "type": w.get("type"),
            "authors": ", ".join(a["author"]["display_name"] for a in (w.get("authorships") or [])[:3]),
            "doi": w.get("doi"), "oa_url": (w.get("open_access") or {}).get("oa_url"), "cited": w.get("cited_by_count"),
            "lang": w.get("language"), "via": "openalex",
        })
    return out


def crossref(q, n, since):
    p = {"query.bibliographic": q, "rows": n, "select": "DOI,title,issued,container-title,author,type,URL"}
    if since:
        p["filter"] = f"from-pub-date:{since}"
    d = get("https://api.crossref.org/works?" + urllib.parse.urlencode(p, safe=",:"))
    out = []
    for w in d.get("message", {}).get("items", []):
        out.append({
            "title": (w.get("title") or [""])[0], "year": ((w.get("issued") or {}).get("date-parts") or [[None]])[0][0],
            "venue": (w.get("container-title") or [""])[0], "type": w.get("type"),
            "authors": ", ".join(f"{a.get('given', '')} {a.get('family', '')}".strip() for a in (w.get("author") or [])[:3]),
            "doi": "https://doi.org/" + w["DOI"] if w.get("DOI") else None, "oa_url": None, "cited": None,
            "lang": w.get("language"), "via": "crossref",
        })
    return out


def bdtd(q, n):
    p = [("lookfor", q), ("type", "AllFields"), ("limit", n)] + [("field[]", f) for f in ("id", "title", "authors", "publicationDates", "urls", "formats")]
    d = get("https://bdtd.ibict.br/vufind/api/v1/search?" + urllib.parse.urlencode(p))
    out = []
    for w in d.get("records", []):
        urls = [u.get("url") for u in (w.get("urls") or []) if u.get("url")]
        out.append({
            "title": w.get("title"), "year": (w.get("publicationDates") or [None])[0], "venue": "BDTD",
            "type": ",".join(w.get("formats") or []) or "thesis",
            "authors": ", ".join(list(((w.get("authors") or {}).get("primary") or {}).keys())[:2]),
            "doi": None, "oa_url": urls[0] if urls else f"https://bdtd.ibict.br/vufind/Record/{w.get('id')}", "cited": None,
            "lang": None, "via": "bdtd",
        })
    return out


def main():
    a = sys.argv[1:]
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    n, since, oa = int(opt("--n", "8")), opt("--from"), "--oa" in a
    skip = {opt("--n"), opt("--from")}
    qs = [x for x in a if not x.startswith("--") and x not in skip]
    for q in qs:
        print(f"=== {q}")
        seen = set()
        extra = [] if oa else crossref(q, max(3, n // 2), since) + ([] if "--sem-bdtd" in a else bdtd(q, max(3, n // 2)))
        for r in openalex(q, n, since, oa) + extra:
            key = (r["doi"] or r["title"] or "").lower()
            if key in seen or not r["title"]:
                continue
            seen.add(key)
            link = r["oa_url"] or r["doi"] or ""
            print(f"- {r['year']} | {r['title'][:110]} | {r['authors'][:60]} | {(r['venue'] or '')[:50]} | {r['type']} | {link}")
        time.sleep(1)


if __name__ == "__main__":
    main()
