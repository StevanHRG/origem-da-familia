# "Ouve" cada frase narrada com um reconhecedor de fala local e aponta as frases cuja transcrição se afasta
# do roteiro (palavra engolida, nome mal pronunciado, data embaralhada). Nada sai do computador.
#
# uso (com o Python das vozes, criado por configurar_voz.py):
#   Windows:       <cache>\venv\Scripts\python.exe -I conferir_voz.py <projeto-de-video> [--lang pt] [--model small] [--min 0.86]
#   macOS/Linux:   <cache>/venv/bin/python -I conferir_voz.py <projeto-de-video> --lang pt
# <cache> é ORIGEM_CACHE ou ~/.cache/origem-da-familia. O modelo "small" (~0,5 GB) é baixado no primeiro uso.
# Frases apontadas: reescreva-as (grafia fonética em "say") ou troque a voz/velocidade e gere de novo só elas:
#   npm run vo -- --only cena-2
import difflib, json, os, re, subprocess, sys, unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comum import cache_dir  # noqa: E402

os.environ.setdefault("HF_HOME", os.path.join(cache_dir(), "huggingface"))
os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")  # aviso inofensivo no Windows
import warnings  # noqa: E402
warnings.filterwarnings("ignore")

import numpy as np  # noqa: E402
from faster_whisper import WhisperModel  # noqa: E402

a = sys.argv[1:]
if not a:
    sys.exit("uso: python -I conferir_voz.py <projeto-de-video> [--lang pt] [--model small] [--min 0.86]")
opt = lambda k, d: a[a.index(k) + 1] if k in a else d
proj, lang, model, thr = a[0], opt("--lang", "pt"), opt("--model", "small"), float(opt("--min", "0.86"))
lang = lang.split("-")[0]

# Os números estão em algarismos no roteiro, mas são falados por extenso: tiramos os números dos dois lados.
NUMW = {
    "pt": "zero um uma dois duas tres quatro cinco seis sete oito nove dez onze doze treze quatorze catorze quinze dezesseis dezessete "
          "dezoito dezenove vinte trinta quarenta cinquenta sessenta setenta oitenta noventa cem cento duzentos duzentas trezentos "
          "trezentas quatrocentos quatrocentas quinhentos quinhentas seiscentos seiscentas setecentos setecentas oitocentos oitocentas "
          "novecentos novecentas mil milhao milhoes primeiro primeira",
    "en": "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen "
          "twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million",
}.get(lang, "").split()
DROP = {"pt": {"e"}, "en": {"and"}}.get(lang, set())  # "mil novecentos e vinte": o "e" some dos dois lados


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()
    s = s.replace("'", "").replace("’", "")
    s = re.sub(r"[^\w\s]", " ", s)
    out = []
    for w in s.split():
        if any(ch.isdigit() for ch in w) or w in NUMW or w in DROP:
            continue
        out.append(w)
    return " ".join(out)


def load16(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


lines = json.load(open(os.path.join(proj, ".vo-tmp", "all-lines.json"), encoding="utf-8"))
m = WhisperModel(model, device="cpu", compute_type="int8")
bad, worst = [], 1.0
for L in lines:
    segs, _ = m.transcribe(load16(os.path.join(proj, "public", "vo", L["base"] + ".wav")), language=lang, beam_size=5)
    hyp = " ".join(s.text.strip() for s in segs)
    r = difflib.SequenceMatcher(None, norm(L["text"]), norm(hyp)).ratio()
    worst = min(worst, r)
    if r < thr:
        bad.append(L["base"])
        print(f'{L["base"]:18s} {r:.2f}  <-- CONFERIR\n   roteiro: {L["text"]}\n   ouvido:  {hyp}', flush=True)
    else:
        print(f'{L["base"]:18s} {r:.2f}', flush=True)
print(f"menor nota {worst:.2f}; APONTADAS: {' '.join(bad) if bad else 'nenhuma'}")
