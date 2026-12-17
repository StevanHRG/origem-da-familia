# Inspeciona um arvore.json: valida, mostra um resumo por geração, calcula a distribuição de origens
# e escreve os alvos de pesquisa (cada lugar x os anos em que a família esteve lá).
#
# uso:
#   python -I arvore.py validar  arvore.json
#   python -I arvore.py resumo   arvore.json
#   python -I arvore.py origens  arvore.json                     # % da ancestralidade por local de nascimento mais antigo conhecido
#   python -I arvore.py alvos    arvore.json pesquisa/alvos.json
#
# (os nomes em inglês validate/summary/origins/targets também funcionam)
#
# Tudo aqui é local. O arquivo de alvos lista só lugares e anos, nunca nomes: é dele que saem as buscas.
import json, re, sys
from collections import defaultdict
from datetime import date

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def year(d):
    if not d:
        return None
    m = re.search(r"\d{4}", str(d))
    return int(m.group()) if m else None


def load(path):
    t = json.load(open(path, encoding="utf-8"))
    for p in t["people"]:
        p.setdefault("birth", {})
        if p["birth"] is None:
            p["birth"] = {}
    return t, {p["id"]: p for p in t["people"]}


def name(p):
    return " ".join(x for x in (p.get("given"), p.get("surname")) if x) or p["id"]


def generations(t, P):
    """Número da geração em relação à pessoa principal: 0 ela, 1 pais, 2 avós, -1 filhos."""
    gen = {t["subject"]: 0}
    todo = [t["subject"]]
    while todo:
        cur = todo.pop()
        p = P[cur]
        for k in ("father", "mother"):
            if p.get(k) and p[k] in P and p[k] not in gen:
                gen[p[k]] = gen[cur] + 1
                todo.append(p[k])
        for c in P.values():
            if cur in (c.get("father"), c.get("mother")) and c["id"] not in gen:
                gen[c["id"]] = gen[cur] - 1
                todo.append(c["id"])
    return gen


def validate(t, P):
    errs, warns = [], []
    if t.get("subject") not in P:
        errs.append("o id de 'subject' não existe em people")
    seen = set()
    for p in t["people"]:
        if p["id"] in seen:
            errs.append(f"id repetido: {p['id']}")
        seen.add(p["id"])
        for k in ("father", "mother"):
            if p.get(k) and p[k] not in P:
                errs.append(f"{p['id']}.{k} aponta para {p[k]}, que não existe")
        b = p.get("birth") or {}
        if not b.get("place"):
            warns.append(f"{p['id']} sem local de nascimento")
        if not year(b.get("date")):
            warns.append(f"{p['id']} sem ano de nascimento")
        by, dy = year(b.get("date")), year((p.get("death") or {}).get("date"))
        for k in ("father", "mother"):
            par = P.get(p.get(k) or "")
            if par and by and year((par.get("birth") or {}).get("date")):
                gap = by - year(par["birth"]["date"])
                if gap < 13 or gap > 70:
                    warns.append(f"{p['id']}: {'pai' if k == 'father' else 'mãe'} {par['id']} é {gap} anos mais velho(a) (confira as datas)")
        if by and dy and dy < by:
            errs.append(f"{p['id']} morre antes de nascer")
    gen = generations(t, P)
    loose = [p["id"] for p in t["people"] if p["id"] not in gen]
    if loose:
        warns.append(f"sem ligação com a pessoa principal: {', '.join(loose)}")
    for e in errs:
        print("ERRO ", e)
    for w in warns:
        print("AVISO", w)
    print("OK" if not errs else f"{len(errs)} erro(s)", f"({len(t['people'])} pessoas, {len(warns)} aviso(s))")
    return not errs


def summary(t, P):
    gen = generations(t, P)
    for g in sorted(set(gen.values()), reverse=True):
        print(f"--- geração {g}")
        for pid in sorted((k for k, v in gen.items() if v == g), key=lambda k: year(P[k]["birth"].get("date")) or 0):
            p = P[pid]
            reg = p.get("registry") or {}
            regs = "/".join(x for x in (reg.get("province"), reg.get("district"), reg.get("locality")) if x)
            d = p.get("death") or {}
            print(f"  {pid:10s} {p.get('sex') or '?'} {p['birth'].get('date') or '?':>10s} {p['birth'].get('place') or '?':22s}"
                  f" f.{d.get('date') or ('vivo' if p.get('living') else '?'):10s} reg: {regs}  [{name(p)}]")
    couples = defaultdict(list)
    for p in t["people"]:
        if p.get("father") and p.get("mother"):
            couples[(p["father"], p["mother"])].append(year(p["birth"].get("date")))
    print("--- casais (casados, no mais tardar, no nascimento do primeiro filho conhecido)")
    for (f, m), ys in couples.items():
        ys = [y for y in ys if y]
        print(f"  {f} + {m}: primeiro filho conhecido {min(ys) if ys else '?'}")


def origins(t, P):
    """Divide a ancestralidade da pessoa principal entre os locais de nascimento dos ancestrais mais antigos conhecidos."""
    share = defaultdict(float)

    def walk(pid, w):
        p = P[pid]
        par = [p.get(k) for k in ("father", "mother") if p.get(k) in P]
        if not par:
            share[p["birth"].get("place") or "desconhecido"] += w
            return
        # um dos pais desconhecido: metade do peso fica no local de nascimento da própria pessoa
        if len(par) == 1:
            share[p["birth"].get("place") or "desconhecido"] += w / 2
        for q in par:
            walk(q, w / 2)

    walk(t["subject"], 1.0)
    rows = sorted(share.items(), key=lambda kv: -kv[1])
    for place, w in rows:
        print(f"  {w * 100:6.2f}%  {place}")
    return rows


ROLE = {
    "birth": "nascimento",
    "baptism": "batismo",
    "death": "falecimento",
    "registry": "registro (cartório ou paróquia onde a família foi registrada)",
    "emig": "emigração (saída)",
    "immi": "imigração (chegada)",
    "resi": "residência",
    "natu": "naturalização",
}


def targets(t, P, out):
    """Um alvo de pesquisa por lugar: quando membros da família nasceram, foram batizados, viveram ou morreram lá."""
    tg = defaultdict(lambda: {"years": [], "roles": set(), "people": set()})

    def add(place, y, role, pid):
        if not place:
            return
        tg[place]["years"].append(y)
        tg[place]["roles"].add(ROLE.get(role, role))
        tg[place]["people"].add(pid)

    for p in t["people"]:
        by = year(p["birth"].get("date"))
        add(p["birth"].get("place"), by, "birth", p["id"])
        bap = p.get("baptism") or {}
        add(bap.get("place"), year(bap.get("date")) or by, "baptism", p["id"])
        dd = p.get("death") or {}
        add(dd.get("place"), year(dd.get("date")), "death", p["id"])
        reg = p.get("registry") or {}
        loc = ", ".join(x for x in (reg.get("locality"), reg.get("district"), reg.get("province")) if x)
        add(loc, by, "registry", p["id"])
        for r in p.get("residences") or []:
            add(r.get("place"), year(r.get("date")) or by, r.get("type", "resi"), p["id"])
    res = []
    for place, v in tg.items():
        ys = [y for y in v["years"] if y]
        res.append({
            "place": place,
            "roles": sorted(v["roles"]),
            "people": sorted(v["people"]),
            # olhar uma geração antes do primeiro nascimento: é quando a família chegou ou já estava lá
            "window": [min(ys) - 30, min(max(ys) + 20, date.today().year)] if ys else None,
            "first_birth": min(ys) if ys else None,
        })
    res.sort(key=lambda r: r["first_birth"] or 9999)
    json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for r in res:
        print(f"  {r['place']:40s} {r['window']}  {', '.join(r['roles'])[:60]}  ({len(r['people'])} pessoa(s))")
    print(f"{len(res)} alvos -> {out}")


CMDS = {"validar": "validate", "resumo": "summary", "origens": "origins", "alvos": "targets"}

if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__ or "uso: python -I arvore.py validar|resumo|origens|alvos arvore.json [pesquisa/alvos.json]")
    cmd, path = CMDS.get(sys.argv[1], sys.argv[1]), sys.argv[2]
    t, P = load(path)
    if cmd == "validate":
        sys.exit(0 if validate(t, P) else 1)
    elif cmd == "summary":
        summary(t, P)
    elif cmd == "origins":
        origins(t, P)
    elif cmd == "targets":
        targets(t, P, sys.argv[3])
    else:
        sys.exit(f"comando desconhecido: {sys.argv[1]} (validar | resumo | origens | alvos)")
