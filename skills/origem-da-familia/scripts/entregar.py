# Gera as cópias de entrega a partir do master do Remotion, com volume padrão de transmissão (-16 LUFS, -1,5 dBTP):
#   <nome>.mp4       1080p, para computador / YouTube
#   <nome>-720p.mp4  pequeno o bastante para WhatsApp e afins (meta: menos de ~30 MB para 10 minutos)
# O loudnorm reamostra internamente (192 kHz); -ar 48000 volta a uma taxa que todo player e site aceita.
# uso: python -I entregar.py out/master.mp4 out/<nome>
import os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comum import need  # noqa: E402

if len(sys.argv) < 3:
    sys.exit("uso: python -I entregar.py out/master.mp4 out/<nome>")
src, base = sys.argv[1], sys.argv[2]
ff = need("ffmpeg", "Instale o ffmpeg (Windows: winget install Gyan.FFmpeg; macOS: brew install ffmpeg).")
AF = ["-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac"]
subprocess.run([ff, "-y", "-v", "error", "-nostats", "-i", src, "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-pix_fmt", "yuv420p",
                "-movflags", "+faststart", *AF, "-b:a", "160k", base + ".mp4"], check=True)
subprocess.run([ff, "-y", "-v", "error", "-nostats", "-i", src, "-vf", "scale=1280:720:flags=lanczos", "-c:v", "libx264", "-preset", "slow",
                "-crf", "27", "-pix_fmt", "yuv420p", "-movflags", "+faststart", *AF, "-b:a", "96k", base + "-720p.mp4"], check=True)
for f in (base + ".mp4", base + "-720p.mp4"):
    print(f"{f}  {os.path.getsize(f) / 1e6:.1f} MB")
