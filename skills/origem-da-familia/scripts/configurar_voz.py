# Configuração única das ferramentas de voz locais, num ambiente Python durável dentro do cache:
#   piper-tts       voz sintética local (vozes pt-BR: faber, cadu, jeff, edresson), modelos de ~63 MB cada
#   faster-whisper  reconhecimento de fala local, usado para conferir cada frase narrada (~0,5 GB no primeiro uso)
#
# uso: python -I configurar_voz.py [--vozes faber,cadu]
#
# Precisa do uv (https://docs.astral.sh/uv/); sem ele, usa o módulo venv do próprio Python.
# Tudo vai para o cache (ORIGEM_CACHE ou ~/.cache/origem-da-familia), inclusive o cache de pacotes do uv.
import json, os, subprocess, sys, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comum import cache_dir, venv_dir, venv_python, voices_dir  # noqa: E402

HF = "https://huggingface.co/rhasspy/piper-voices/resolve/main/pt/pt_BR"
QUALITY = {"faber": "medium", "cadu": "medium", "jeff": "medium", "edresson": "low"}


def download_voice(name):
    q = QUALITY.get(name, "medium")
    base = f"pt_BR-{name}-{q}"
    os.makedirs(voices_dir(), exist_ok=True)
    for ext in (".onnx.json", ".onnx"):
        dst = os.path.join(voices_dir(), base + ext)
        if os.path.exists(dst) and os.path.getsize(dst) > 0:
            continue
        url = f"{HF}/{name}/{q}/{base}{ext}"
        print("baixando", url, flush=True)
        tmp = dst + ".part"
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "origem-da-familia/1.0"}), timeout=120) as r, open(tmp, "wb") as f:
            while chunk := r.read(1 << 20):
                f.write(chunk)
        os.replace(tmp, dst)
    json.load(open(os.path.join(voices_dir(), base + ".onnx.json"), encoding="utf-8"))
    return base


def main():
    a = sys.argv[1:]
    vozes = (a[a.index("--vozes") + 1] if "--vozes" in a else "faber").split(",")
    os.makedirs(cache_dir(), exist_ok=True)
    env = dict(os.environ, UV_CACHE_DIR=os.path.join(cache_dir(), "uv-cache"), UV_PYTHON_INSTALL_DIR=os.path.join(cache_dir(), "python"))
    py = venv_python()
    ok = os.path.exists(py) and subprocess.run([py, "-c", "import faster_whisper, numpy\ntry:\n import piper_tts\nexcept ImportError:\n import piper"], capture_output=True).returncode == 0
    if ok:
        print("ambiente já configurado:", venv_dir())
    else:
        uv = None
        try:
            uv = subprocess.run(["uv", "--version"], capture_output=True).returncode == 0
        except FileNotFoundError:
            pass
        if uv:
            subprocess.run(["uv", "venv", "--python", "3.12", venv_dir()], check=True, env=env)
            subprocess.run(["uv", "pip", "install", "--python", py, "piper-tts", "faster-whisper", "numpy"], check=True, env=env)
        else:
            print("uv não encontrado; usando python -m venv (mais lento)")
            subprocess.run([sys.executable, "-m", "venv", venv_dir()], check=True)
            subprocess.run([py, "-m", "pip", "install", "-q", "piper-tts", "faster-whisper", "numpy"], check=True)
        subprocess.run([py, "-c", "import faster_whisper, numpy\ntry:\n import piper_tts\nexcept ImportError:\n import piper"], check=True)
    for v in vozes:
        print("voz pronta:", download_voice(v.strip()))
    print(f"pronto. Python das vozes: {py}\nvozes em: {voices_dir()}\n(o modelo de reconhecimento de fala é baixado na primeira conferência)")


if __name__ == "__main__":
    main()
