# Funções compartilhadas pelos scripts (caminhos do cache e do Python das ferramentas de voz).
#
# O cache guarda o ambiente Python das vozes, os modelos de voz (Piper), o modelo de reconhecimento de fala
# (faster-whisper) e os dados do mapa (Natural Earth): alguns GB. Por padrão fica em ~/.cache/origem-da-familia;
# defina a variável de ambiente ORIGEM_CACHE para outro disco (ex.: D:\cache-origem) se o disco principal estiver cheio.
import os, shutil, sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

WIN = os.name == "nt"


def cache_dir():
    return os.path.abspath(os.path.expanduser(os.environ.get("ORIGEM_CACHE") or os.path.join("~", ".cache", "origem-da-familia")))


def venv_dir():
    return os.path.join(cache_dir(), "venv")


def venv_python():
    v = venv_dir()
    return os.path.join(v, "Scripts", "python.exe") if WIN else os.path.join(v, "bin", "python")


def voices_dir():
    return os.path.join(cache_dir(), "piper-voices")


def need(cmd, hint):
    path = shutil.which(cmd)
    if not path:
        sys.exit(f"'{cmd}' não encontrado. {hint}")
    return path


SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
