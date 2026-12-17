# Converte a planilha da árvore (modelo em assets/modelo-arvore.csv) em arvore.json.
# Aceita .csv (vírgula, ponto e vírgula ou tab; UTF-8 ou a codificação do Excel no Windows) e .xlsx.
#
# uso: python -I importar_planilha.py minha-arvore.csv arvore.json
#      python -I importar_planilha.py minha-arvore.xlsx arvore.json
#
# Colunas (a ordem não importa; maiúsculas e acentos no cabeçalho são ignorados):
#   id, nome, sobrenome, sexo, parentesco,
#   nascimento_data, nascimento_local, batismo_data, batismo_local, falecimento_data, falecimento_local,
#   pai_id, mae_id, conjuge_id, casamento_data, casamento_local, residencias, historia_da_familia, observacoes
# A primeira linha com nome preenchido é a pessoa principal (você). Linhas sem nome são ignoradas.
# Datas: 20/06/1995, 1995, ~1869 (ou "c. 1869", "cerca de 1869"), 1849/1851 (entre dois anos).
# residencias: "1891: Santos; 1891: Ribeirão Preto; 1958: São Paulo"
# historia_da_familia: o que a família conta sobre essa pessoa (vai para oral_history, sempre como tradição).
import csv, io, json, os, re, sys, unicodedata, zipfile
import xml.etree.ElementTree as ET
from datetime import date, timedelta

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def key(s):
    s = unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode().lower().strip()
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")


def read_xlsx(path):
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    z = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", ns):
            shared.append("".join(t.text or "" for t in si.iter("{%s}t" % ns["m"])))
    sheet = sorted(n for n in z.namelist() if n.startswith("xl/worksheets/sheet"))[0]
    rows = []
    for row in ET.fromstring(z.read(sheet)).iter("{%s}row" % ns["m"]):
        cells = {}
        for c in row.findall("m:c", ns):
            ref = re.match(r"[A-Z]+", c.get("r")).group()
            col = 0
            for ch in ref:
                col = col * 26 + ord(ch) - 64
            v = c.find("m:v", ns)
            t = c.get("t")
            if t == "s" and v is not None:
                val = shared[int(v.text)]
            elif t == "inlineStr":
                val = "".join(x.text or "" for x in c.iter("{%s}t" % ns["m"]))
            else:
                val = v.text if v is not None else ""
            cells[col - 1] = val
        if cells:
            rows.append([cells.get(i, "") for i in range(max(cells) + 1)])
    return rows


def read_csv(path):
    raw = open(path, "rb").read()
    for enc in ("utf-8-sig", "cp1252"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    first = text.splitlines()[0] if text else ""
    delim = max(";,\t", key=first.count)
    return list(csv.reader(io.StringIO(text), delimiter=delim))


def parse_date(s, excel=False):
    s = str(s or "").strip()
    if not s:
        return None
    if excel and re.fullmatch(r"\d+(\.0+)?", s) and 1 < float(s) < 80000:  # número de série de data do Excel
        return (date(1899, 12, 30) + timedelta(days=int(float(s)))).isoformat()
    approx = bool(re.match(r"(~|c\.|ca\.|cerca de|aprox|por volta de)", s, re.I))
    s2 = re.sub(r"^(~|c\.|ca\.|cerca de|aproximadamente|aprox\.?|por volta de)\s*", "", s, flags=re.I)
    m = re.fullmatch(r"(\d{4})\s*[/-]\s*(\d{4})", s2)
    if m:
        return f"{m.group(1)}/{m.group(2)}"
    m = re.fullmatch(r"(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})", s2)
    if m:
        d, mo, y = map(int, m.groups())
        return ("~" if approx else "") + f"{y:04d}-{mo:02d}-{d:02d}"
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", s2)
    if m:
        return ("~" if approx else "") + s2
    m = re.search(r"\d{4}", s2)
    return ("~" if approx else "") + m.group() if m else None


def sex(s):
    s = key(s)
    return "M" if s[:1] in ("m", "h") else "F" if s[:1] == "f" else None


def residences(s):
    out = []
    for part in re.split(r"[;\n]", str(s or "")):
        part = part.strip()
        if not part:
            continue
        m = re.match(r"(~?\d{4}(?:\s*[/-]\s*\d{4})?)\s*[:,-]?\s*(.+)", part)
        if m:
            out.append({"type": "resi", "place": m.group(2).strip(), "date": parse_date(m.group(1))})
        else:
            out.append({"type": "resi", "place": part})
    return out


def main(src, out):
    excel = src.lower().endswith((".xlsx", ".xlsm"))
    rows = read_xlsx(src) if excel else read_csv(src)
    rows = [r for r in rows if any(str(c).strip() for c in r)]
    head = [key(h) for h in rows[0]]
    alias = {"mae": "mae_id", "pai": "pai_id", "conjuge": "conjuge_id", "nascimento": "nascimento_data", "local_de_nascimento": "nascimento_local",
             "falecimento": "falecimento_data", "obito_data": "falecimento_data", "obito_local": "falecimento_local", "historia": "historia_da_familia",
             "notas": "observacoes", "residencia": "residencias", "genero": "sexo"}
    head = [alias.get(h, h) for h in head]
    recs = [dict(zip(head, [str(c).strip() for c in r])) for r in rows[1:]]
    recs = [r for r in recs if r.get("nome") or r.get("sobrenome")]
    if not recs:
        sys.exit("nenhuma pessoa encontrada: preencha ao menos a coluna 'nome'")
    for i, r in enumerate(recs):
        r["id"] = r.get("id") or f"p{i}"
    ids = {r["id"] for r in recs}
    ref = lambda v: v if v in ids else None
    people, events, oral, review, seen_couples = [], [], [], [], set()
    for r in recs:
        dd, dp = parse_date(r.get("falecimento_data"), excel), r.get("falecimento_local") or None
        bd, bp = parse_date(r.get("batismo_data"), excel), r.get("batismo_local") or None
        birth = {"date": parse_date(r.get("nascimento_data"), excel), "place": r.get("nascimento_local") or None}
        if not birth["place"] and bp:
            birth["place"] = bp
            review.append(f"{r['id']}: local de nascimento completado com o local do batismo ({bp})")
        if not birth["date"] and bd:
            birth["date"] = "~" + bd.lstrip("~")[:4]
        for k in ("pai_id", "mae_id", "conjuge_id"):
            if r.get(k) and r[k] not in ids:
                review.append(f"{r['id']}: {k} '{r[k]}' não corresponde a nenhuma linha preenchida")
        people.append({
            "id": r["id"], "given": r.get("nome") or None, "surname": r.get("sobrenome") or None, "sex": sex(r.get("sexo")),
            "relation": r.get("parentesco") or None,
            "birth": birth,
            "baptism": {"date": bd, "place": bp} if bd or bp else None,
            "death": {"date": dd, "place": dp} if dd or dp else None,
            "living": not (dd or dp or key(r.get("vivo")) in ("nao", "n")),
            "father": ref(r.get("pai_id")), "mother": ref(r.get("mae_id")),
            "residences": residences(r.get("residencias")),
            "notes": r.get("observacoes") or None,
        })
        sp = ref(r.get("conjuge_id"))
        if sp and frozenset((r["id"], sp)) not in seen_couples and (r.get("casamento_data") or r.get("casamento_local")):
            seen_couples.add(frozenset((r["id"], sp)))
            events.append({"type": "marriage", "people": [r["id"], sp], "date": parse_date(r.get("casamento_data"), excel),
                           "place": r.get("casamento_local") or None})
        if r.get("historia_da_familia"):
            oral.append({"about": [r["id"]], "text": r["historia_da_familia"], "from": "planilha da família"})
    tree = {"subject": recs[0]["id"], "source": {"type": "planilha", "file": os.path.basename(src), "imported": date.today().isoformat()},
            "people": people, "events": events, "oral_history": oral, "review": review}
    json.dump(tree, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(people)} pessoas, {len(events)} casamentos, {len(oral)} histórias da família, pessoa principal {recs[0]['id']} -> {out}")
    for x in review:
        print("REVISAR", x)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit("uso: python -I importar_planilha.py minha-arvore.csv|.xlsx arvore.json")
    main(sys.argv[1], sys.argv[2])
