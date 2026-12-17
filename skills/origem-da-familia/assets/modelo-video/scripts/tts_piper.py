# Narração em lote com o Piper (TTS aberto, roda no computador; vozes pt-BR baixadas uma vez do Hugging Face).
# uso: python -I tts_piper.py lines.json pasta-de-saida voz [velocidade]
#   lines.json: [{"base": "abertura-1", "text": "...", "seed": 7}, ...]
#   voz: faber | cadu | jeff | edresson (ou o nome completo, ex. pt_BR-faber-medium)
#   velocidade: length_scale do Piper (1.0 = normal; 1.1 = 10% mais devagar, bom para narração)
# As vozes ficam em ORIGEM_VOICES, ou <ORIGEM_CACHE ou ~/.cache/origem-da-familia>/piper-voices.
import json, os, sys, time, urllib.request, wave

try:
    from piper_tts import PiperVoice, SynthesisConfig
except ImportError:  # versões antigas do pacote
    from piper import PiperVoice, SynthesisConfig

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

QUALITY = {"faber": "medium", "cadu": "medium", "jeff": "medium", "edresson": "low"}
cache = os.path.abspath(os.path.expanduser(os.environ.get("ORIGEM_CACHE") or os.path.join("~", ".cache", "origem-da-familia")))
vdir = os.environ.get("ORIGEM_VOICES") or os.path.join(cache, "piper-voices")

lines = json.load(open(sys.argv[1], encoding="utf-8"))
out, voice = sys.argv[2], sys.argv[3]
speed = float(sys.argv[4]) if len(sys.argv) > 4 else 1.08
if not voice.startswith("pt_BR-") and "-" not in voice:
    voice = f"pt_BR-{voice}-{QUALITY.get(voice, 'medium')}"
model = os.path.join(vdir, voice + ".onnx")
if not os.path.exists(model):
    lang, name, q = voice.split("-")
    os.makedirs(vdir, exist_ok=True)
    for ext in (".onnx.json", ".onnx"):
        url = f"https://huggingface.co/rhasspy/piper-voices/resolve/main/{lang.split('_')[0]}/{lang}/{name}/{q}/{voice}{ext}"
        print("baixando", url, flush=True)
        urllib.request.urlretrieve(url, os.path.join(vdir, voice + ext))
tts = PiperVoice.load(model)
cfg = SynthesisConfig(length_scale=speed)
for L in lines:
    t = time.time()
    path = os.path.join(out, L["base"] + ".wav")
    with wave.open(path, "wb") as w:
        tts.synthesize_wav(L["text"], w, syn_config=cfg)
    with wave.open(path, "rb") as w:
        secs = w.getnframes() / w.getframerate()
    print(f'{L["base"]}\t{secs:.2f}s\t({time.time() - t:.1f}s)', flush=True)
