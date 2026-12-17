# Histórico e formação administrativa de um município brasileiro, pela API pública do IBGE (sem chave).
# A "formação administrativa" diz de que município o lugar era distrito, quando se emancipou e os nomes
# antigos: é o melhor dado para saber a que vila, termo ou município um lugar pertencia num certo ano.
#
# uso: python -I ibge.py "Quixadá" [--uf CE] [--curto]
#      python -I ibge.py "Bonfim Paulista" --uf SP          (distritos também: mostra o município a que pertencem)
#
#   --uf     sigla do estado, para desempatar homônimos (há muitos "São José", "Santa Cruz"...)
#   --curto  só a formação administrativa, sem o texto histórico
#
# Fonte: servicodados.ibge.gov.br (localidades e biblioteca; o mesmo texto da página "Histórico" do IBGE Cidades).
# Mande só o nome do lugar. Nunca o nome de uma pessoa.
import json, os, sys, time, unicodedata, urllib.request

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _comum import cache_dir  # noqa: E402

UA = {"User-Agent": "family-history-research/1.0 (personal, non-commercial)", "Accept": "application/json"}
API = "https://servicodados.ibge.gov.br/api/v1/"


def get(path):
    err = None
    for wait in (0, 4, 12):
        time.sleep(wait)
        try:
            raw = urllib.request.urlopen(urllib.request.Request(API + path, headers=UA), timeout=60).read()
            return json.loads(raw.decode("utf-8"))  # a biblioteca diz XML no cabeçalho, mas manda JSON
        except Exception as e:  # noqa: BLE001
            err = e
    sys.exit(f"falha na consulta ao IBGE ({path}): {err}")


def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return " ".join(s.replace("-", " ").replace("'", " ").split())


def lista(kind):
    """Lista nivelada de municípios ou distritos, guardada no cache por 30 dias."""
    f = os.path.join(cache_dir(), f"ibge-{kind}.json")
    if os.path.exists(f) and time.time() - os.path.getmtime(f) < 30 * 86400:
        return json.load(open(f, encoding="utf-8"))
    d = get(f"localidades/{kind}?view=nivelado")
    os.makedirs(cache_dir(), exist_ok=True)
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False)
    return d


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit('uso: python -I ibge.py "Nome do município ou distrito" [--uf SP] [--curto]')
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    nome, uf = norm(a[0]), (opt("--uf") or "").upper()
    mun = [m for m in lista("municipios") if norm(m["municipio-nome"]) == nome and (not uf or m["UF-sigla"] == uf)]
    alvos = [(m["municipio-id"], m["municipio-nome"], m["UF-sigla"], None) for m in mun]
    if not alvos:
        dis = [d for d in lista("distritos") if norm(d["distrito-nome"]) == nome and (not uf or d["UF-sigla"] == uf)]
        alvos = [(d["municipio-id"], d["municipio-nome"], d["UF-sigla"], d["distrito-nome"]) for d in dis]
    if not alvos:
        print("nada encontrado: confira a grafia atual; nomes antigos aparecem dentro da formação administrativa do município atual "
              "(use lugares.py para descobrir o nome atual)")
        return
    if len(alvos) > 1:
        print(f"{len(alvos)} lugares com esse nome: " + "; ".join(f"{n} ({u})" for _, n, u, _ in alvos) + ". Use --uf para escolher.\n")
    for mid, mnome, muf, distrito in alvos[:3]:
        if distrito:
            print(f"Distrito de {distrito}, no município de {mnome} ({muf})")
        d = get(f"biblioteca?codmun={mid}&aspas=3")
        r = next(iter(d.values()), {}) if isinstance(d, dict) else {}
        print(f"=== {r.get('MUNICIPIO') or mnome} · {r.get('ESTADO') or muf} · código IBGE {mid}")
        print(f"https://cidades.ibge.gov.br/brasil/{muf.lower()}/{norm(mnome).replace(' ', '-')}/historico")
        if r.get("GENTILICO"):
            print("gentílico:", r["GENTILICO"])
        print("\n--- formação administrativa\n" + (r.get("FORMACAO_ADMINISTRATIVA") or "(sem texto)").strip())
        if "--curto" not in a:
            print("\n--- histórico\n" + (r.get("HISTORICO") or "(sem texto)").strip())
        if r.get("HISTORICO_FONTE"):
            print("\n--- fonte do histórico (cite-a; o texto do IBGE é secundário)\n" + r["HISTORICO_FONTE"].strip())
        ds = get(f"localidades/municipios/{mid}/distritos")
        if len(ds) > 1:
            print("\n--- distritos atuais (muitos são antigas vilas e freguesias): " + ", ".join(x["nome"] for x in ds))
        print()


if __name__ == "__main__":
    main()
