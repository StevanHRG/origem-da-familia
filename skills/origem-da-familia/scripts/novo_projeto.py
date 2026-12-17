# Copia o modelo de vídeo (Remotion) para uma pasta nova e instala as dependências.
# uso: python -I novo_projeto.py <pasta>      (ex.: python -I novo_projeto.py minha-familia/video)
import os, shutil, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comum import SKILL_DIR, need  # noqa: E402

if len(sys.argv) < 2:
    sys.exit("uso: python -I novo_projeto.py <pasta>")
dst = os.path.abspath(sys.argv[1])
if os.path.exists(os.path.join(dst, "package.json")):
    sys.exit(f"{dst} já tem um projeto")
npm = need("npm", "Instale o Node.js 20 ou mais novo: https://nodejs.org")
src = os.path.join(SKILL_DIR, "assets", "modelo-video")
shutil.copytree(src, dst, dirs_exist_ok=True, ignore=shutil.ignore_patterns("node_modules", "out", ".vo-tmp"))
subprocess.run([npm, "ci", "--loglevel=error", "--no-audit", "--no-fund"], cwd=dst, check=True)
print(f"projeto pronto: {dst}\n(preencha src/data/*.json e depois: npm run geo && npm run check)")
