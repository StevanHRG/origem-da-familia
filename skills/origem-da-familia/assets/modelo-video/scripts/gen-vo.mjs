// Sintetiza a narração no computador, um WAV por linha de legenda, e escreve src/data/timeline.json
// (os quadros de cada linha e cena). Nada sai do computador.
//
// uso:
//   node scripts/gen-vo.mjs --engine piper --voice faber              # pt-BR, Piper (aberto, local). Vozes: faber, cadu, jeff, edresson
//   node scripts/gen-vo.mjs --engine piper --voice cadu --speed 1.1   # velocidade: 1.0 normal, 1.1 = 10% mais devagar (padrão 1.08)
//   node scripts/gen-vo.mjs --engine windows --voice "Microsoft Maria Desktop"   # vozes do Windows (SAPI), sem instalar nada
//   node scripts/gen-vo.mjs --engine say --voice Luciana              # vozes do macOS (say -v '?' lista todas)
//   node scripts/gen-vo.mjs --timeline-only                           # refaz os tempos depois de editar story.json sem sintetizar de novo
//   ... --only abertura-2,seca-1                                      # sintetiza de novo só estas linhas
//   ... --all                                                         # sintetiza tudo de novo
//
// O Piper precisa do ambiente criado pelo scripts/configurar_voz.py da skill (ou defina ORIGEM_TTS_PYTHON
// com um Python que tenha o piper-tts). O cache fica em ORIGEM_CACHE ou ~/.cache/origem-da-familia.
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const args = process.argv.slice(2);
const opt = (k, d) => (args.includes(k) ? args[args.indexOf(k) + 1] : d);
const ENGINE = opt("--engine", "piper");
const VOICE = opt("--voice", { piper: "faber", windows: "Microsoft Maria Desktop", say: "Luciana" }[ENGINE]);
const SPEED = opt("--speed", "1.08");
const ONLY = opt("--only") ? new Set(opt("--only").split(",")) : null;
const TIMELINE_ONLY = args.includes("--timeline-only");
const CACHE = process.env.ORIGEM_CACHE || path.join(os.homedir(), ".cache", "origem-da-familia");
const TTS_PY = process.env.ORIGEM_TTS_PYTHON ||
  (process.platform === "win32" ? path.join(CACHE, "venv", "Scripts", "python.exe") : path.join(CACHE, "venv", "bin", "python"));

const FPS = 30;
const LEAD = 0.7, GAP = 0.5, TAIL = 1.1, CARD_LEAD = 2.1; // seconds
const story = JSON.parse(fs.readFileSync("src/data/story.json", "utf8"));
const seeds = fs.existsSync("scripts/seeds.json") ? JSON.parse(fs.readFileSync("scripts/seeds.json", "utf8")) : {};
fs.mkdirSync("public/vo", { recursive: true });
fs.mkdirSync(".vo-tmp", { recursive: true });

const lines = [];
for (const sc of story) (sc.say || []).forEach((text, k) => lines.push({ base: `${sc.id}-${k + 1}`, text, seed: seeds[`${sc.id}-${k + 1}`] ?? 7 }));
fs.writeFileSync(".vo-tmp/all-lines.json", JSON.stringify(lines, null, 1));

if (!TIMELINE_ONLY) {
  const todo = ONLY ? lines.filter((l) => ONLY.has(l.base)) : lines.filter((l) => !fs.existsSync(`public/vo/${l.base}.wav`) || args.includes("--all"));
  if (!ONLY && !args.includes("--all") && todo.length < lines.length) console.log(`${lines.length - todo.length} linhas já existem (use --all para refazer)`);
  if (todo.length && ENGINE === "piper") {
    if (!fs.existsSync(TTS_PY)) throw new Error(`Python das vozes não encontrado em ${TTS_PY}: rode antes o scripts/configurar_voz.py da skill`);
    fs.writeFileSync(".vo-tmp/lines.json", JSON.stringify(todo, null, 1));
    execFileSync(TTS_PY, ["-I", "scripts/tts_piper.py", ".vo-tmp/lines.json", ".vo-tmp", VOICE, SPEED], { stdio: ["ignore", "inherit", "inherit"] });
  } else if (todo.length && ENGINE === "windows") {
    // vozes SAPI do Windows; usa o Windows PowerShell 5.1, que traz o System.Speech
    const ps = "Add-Type -AssemblyName System.Speech; $s = New-Object System.Speech.Synthesis.SpeechSynthesizer; " +
      "$s.SelectVoice($env:FMS_VOICE); $s.Rate = [int]$env:FMS_RATE; $s.SetOutputToWaveFile($env:FMS_OUT); " +
      "$s.Speak([IO.File]::ReadAllText($env:FMS_TXT, [Text.Encoding]::UTF8)); $s.Dispose()";
    const rate = String(Math.round((1 - Number(SPEED)) * 10));
    for (const l of todo) {
      fs.writeFileSync(".vo-tmp/line.txt", l.text, "utf8");
      execFileSync("powershell.exe", ["-NoProfile", "-NonInteractive", "-Command", ps], {
        env: { ...process.env, FMS_VOICE: VOICE, FMS_RATE: rate, FMS_OUT: path.resolve(`.vo-tmp/${l.base}.wav`), FMS_TXT: path.resolve(".vo-tmp/line.txt") },
      });
      console.log(l.base);
    }
  } else if (todo.length && ENGINE === "say") {
    for (const l of todo) {
      fs.writeFileSync(".vo-tmp/line.txt", l.text);
      execFileSync("say", ["-v", VOICE, "-f", ".vo-tmp/line.txt", "-o", `.vo-tmp/${l.base}.aiff`]);
      execFileSync("ffmpeg", ["-y", "-v", "error", "-i", `.vo-tmp/${l.base}.aiff`, `.vo-tmp/${l.base}.wav`]);
      console.log(l.base);
    }
  } else if (todo.length) {
    throw new Error(`motor desconhecido: ${ENGINE} (piper | windows | say)`);
  }
  for (const l of todo) {
    // 48 kHz mono, com fades de 30 ms para os cortes nunca estalarem
    execFileSync("ffmpeg", ["-y", "-v", "error", "-i", `.vo-tmp/${l.base}.wav`, "-af", "afade=t=in:d=0.03,areverse,afade=t=in:d=0.03,areverse",
      "-ar", "48000", "-ac", "1", `public/vo/${l.base}.wav`]);
  }
}

// ---- timeline ----
const dur = (f) => parseFloat(execFileSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).toString());
const scenes = [];
let cursor = 0;
for (const sc of story) {
  let t = LEAD + (sc.card ? CARD_LEAD : 0);
  const out = (sc.say || []).map((text, k) => {
    const f = `public/vo/${sc.id}-${k + 1}.wav`;
    if (!fs.existsSync(f)) throw new Error(`falta ${f}: rode sem --timeline-only`);
    const d = dur(f);
    const line = { file: `vo/${sc.id}-${k + 1}.wav`, text, from: Math.round(t * FPS), frames: Math.ceil(d * FPS) };
    t += d + GAP;
    return line;
  });
  const frames = out.length ? Math.ceil((t - GAP + TAIL) * FPS) : Math.round((sc.dur || 6) * FPS);
  scenes.push({ id: sc.id, from: cursor, frames, lines: out });
  cursor += frames;
}
fs.writeFileSync("src/data/timeline.json", JSON.stringify({ fps: FPS, total: cursor, voice: `${ENGINE}/${VOICE}`, scenes }, null, 1));
console.log(`linha do tempo: ${(cursor / FPS).toFixed(1)} s, ${lines.length} linhas, ${scenes.length} cenas`);
