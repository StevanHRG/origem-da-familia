# Verificações técnicas de um vídeo pronto: duração, volume, silêncios longos e tremor do texto.
# uso: python -I qa_video.py out/<nome>.mp4 [t1 t2 ...]   (t = segundos para checar o tremor; padrão 20 60)
import os, re, shutil, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comum import need  # noqa: E402

if len(sys.argv) < 2:
    sys.exit("uso: python -I qa_video.py out/<nome>.mp4 [t1 t2 ...]")
f = sys.argv[1]
ts = sys.argv[2:] or ["20", "60"]
ff = need("ffmpeg", "Instale o ffmpeg.")
fp = need("ffprobe", "Instale o ffmpeg (inclui o ffprobe).")
run = lambda *a: subprocess.run(list(a), capture_output=True, text=True, encoding="utf-8", errors="replace")

print("==", os.path.basename(f))
print(run(fp, "-v", "error", "-show_entries", "format=duration,size:stream=codec_name,width,height,r_frame_rate", "-of", "compact=p=0", f).stdout.strip())
print("== volume (meta: integrado -16 LUFS, pico verdadeiro abaixo de -1 dBTP)")
out = run(ff, "-nostats", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-").stderr
for line in [l for l in out.splitlines() if re.match(r"\s+(I:|Peak:)", l)][-2:]:
    print(line)
print("== silêncios acima de 3,5 s (esperados só nos cartões de capítulo e no fim)")
out = run(ff, "-nostats", "-i", f, "-af", "silencedetect=n=-45dB:d=3.5", "-f", "null", "-").stderr
for m in re.findall(r"silence_start: ([0-9.]+)", out):
    print(f"  em {m} s")
print("== tremor: faixa das legendas em quadros seguidos (inf ou > 45 dB = texto estável)")
tmp = tempfile.mkdtemp()
try:
    for t in ts:
        a, b = os.path.join(tmp, "f1.png"), os.path.join(tmp, "f2.png")
        run(ff, "-v", "error", "-y", "-ss", t, "-i", f, "-frames:v", "2", "-vf", "crop=iw*0.78:ih*0.14:iw*0.11:ih*0.79", os.path.join(tmp, "f%d.png"))
        m = re.search(r"average:([a-z0-9.]+)", run(ff, "-hide_banner", "-i", a, "-i", b, "-lavfi", "psnr", "-f", "null", "-").stderr)
        print(f"  t={t}s  PSNR médio {m.group(1) if m else '?'}")
finally:
    shutil.rmtree(tmp, ignore_errors=True)
