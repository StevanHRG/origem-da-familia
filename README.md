# Origem da Família

**English** · [Português (Brasil)](README.pt-BR.md)

**Give Claude your family tree: it researches every place your ancestors lived, in the years they lived there, writes a sourced report, and tells your family's migration as a narrated, animated map video, in Brazilian Portuguese.**

`origem-da-familia` ("family origins") is a skill and plugin for [Claude Code](https://code.claude.com). It is the Brazilian adaptation of [family-migration-story](https://github.com/f/family-migration-story) by Fatih Kadir Akın, which was built for Turkish families. Everything that was country-specific has been rebuilt for Brazilian genealogy: sources, archives, laws, record types, voice and scripts that also run on Windows.

Input can be:
- a **spreadsheet** (a ready-made template for Excel or Google Sheets: you, your parents, grandparents and great-grandparents);
- a **GEDCOM** file exported from FamilySearch, MyHeritage, Ancestry or Geni;
- or just a **typed list** in the chat ("my grandmother was born in Quixadá in 1934…").

The skill talks to the user in Brazilian Portuguese and writes the report and narration in Portuguese. The instructions in this README are for anyone who wants to use it, fork it or adapt it to another country.

## What it produces

1. **Research dossier** (`pesquisa/dossie.json`): every place the family lived is researched for the years they were there. Sources include Brazilian censuses (1872, 1890, 1920, 1940…), newspapers in the National Library's Hemeroteca Digital, each municipality's history and administrative lineage from IBGE (when it became a municipality, what it split from, former names), the Arquivo Nacional, parish registers via the FamilySearch catalogue, theses and papers (SciELO, BDTD, OpenAlex, Crossref), digitised books (Internet Archive, HathiTrust), and archives in the countries of origin (Antenati for Italy, DigitArq for Portugal, PARES for Spain). Each finding carries its source and a confidence grade.
2. **HTML report** (`relatorio.html`) with:
   - the ancestry mix by place of origin;
   - the people, generation by generation;
   - each place then and now;
   - a timeline merging family events with Brazilian and world events;
   - open questions (and where to look for answers);
   - the bibliography.
3. **Map video** (`video/out/*.mp4`), made with [Remotion](https://www.remotion.dev):
   - mother's and father's sides told on one interleaved timeline ("meanwhile, in the backlands…");
   - migration routes drawn on the map, with period photographs;
   - laws and events (abolition of slavery, the 1889 Great Naturalization, droughts, the Estado Novo…) woven into the story;
   - Portuguese narration generated on your own machine with [Piper](https://github.com/OHF-Voice/piper1-gpl); nothing is sent to a cloud voice service.

## What changed from the original

| | Original (Turkey) | This version (Brazil) |
|---|---|---|
| Input | Turkish government genealogy PDF (e-Devlet), GEDCOM | Spreadsheet template (CSV/XLSX), GEDCOM with baptisms (CHR/BAPM), typed list |
| Sources | Ottoman archives, provincial yearbooks, DergiPark | Hemeroteca Digital, IBGE, Arquivo Nacional, São Paulo Immigration Museum, FamilySearch by place, BDTD, SciELO, Antenati, DigitArq, PARES, SlaveVoyages |
| Historical context | Balkan Wars, 1923 population exchange, 1934 Surname Law | A timeline of Brazilian laws and events (civil registration in 1889, abolition, Great Naturalization, droughts, Estado Novo…) and a guide to reading Brazilian records |
| Voice | yazgi-tts (Turkish) | Piper pt-BR (voices faber, cadu, jeff, edresson), Windows or macOS voices |
| OS | macOS (zsh scripts) | Windows, macOS and Linux (Python scripts) |
| Example | Fictional family from Thessaloniki and Of | Fictional family from the Veneto and Quixadá who meet in São Paulo |

## Recommended model: Claude Opus 5.5, effort `xhigh`

This is a long, multi-step job: Claude reads dozens of sources, makes hundreds of tool calls, grades the findings, then builds and checks the story and the video. It works best with **Claude Opus 5.5** at **xhigh** effort:

```bash
claude --model claude-opus-5-5 --effort xhigh
```

In an open session: `/model claude-opus-5-5`, then `/effort xhigh`. The skill itself asks for that model and effort when you call `/origem-da-familia`. If your account doesn't have that model, use the strongest one you have.

## Install

From a terminal:

```bash
claude plugin marketplace add StevanHRG/origem-da-familia
claude plugin install origem-da-familia@origem-da-familia
```

Or inside a Claude Code session:

```text
/plugin marketplace add StevanHRG/origem-da-familia
/plugin install origem-da-familia@origem-da-familia
```

Then restart Claude Code or run `/reload-plugins`. To update: `claude plugin update origem-da-familia@origem-da-familia`.

To use just the skill folder, without the plugin system:

```bash
git clone https://github.com/StevanHRG/origem-da-familia.git
cp -R origem-da-familia/skills/origem-da-familia ~/.claude/skills/
```

### Requirements

| For | You need |
|---|---|
| Everything | An up-to-date Claude Code with web search enabled |
| Research and report | Python 3.10+ (standard library only) |
| Video | Node.js 20+, ffmpeg/ffprobe, [uv](https://docs.astral.sh/uv/) and about 5 GB of free disk |

On Windows, use `python` (Windows' `python3` alias only opens the Microsoft Store). The video models (Piper voices of ~63 MB each, faster-whisper ~0.5 GB for checking the narration, and Remotion's browser) download once, on first use. If your system drive is full, keep that cache on another drive:

```powershell
setx ORIGEM_CACHE "D:\origem-cache"
```

(then open a new terminal). Works on Windows, macOS and Linux.

## How to use it

### 1. Gather what you have

Start with yourself and go up one generation at a time. Brazilian documents help a lot:

- **Your birth certificate** names your parents and usually your **grandparents**.
- Your parents' and grandparents' **marriage certificates** give ages, places of origin ("natural de…") and each spouse's parents. Ask the registry office (cartório) for a **certidão de inteiro teor**, a full copy of the original entry.
- **Talk to older relatives.** Ask where each grandparent and great-grandparent was born, when, whether the family came from another country or state, and what stories are told about it (a ship, a drought, a trunk, a coffee farm). Those stories go into the research too, marked as family tradition.
- Before 1889 there was no compulsory civil registration in Brazil: the record of a birth is the **baptism** in the parish register. [FamilySearch](https://www.familysearch.org) (free) has millions of digitised Brazilian baptisms, marriages and burials, where you can search your relatives' names yourself.

You don't need everything. Birthplaces and years for parents and grandparents are enough for a good first round; each extra great-grandparent opens a new chapter.

### 2. Fill in the spreadsheet (or export a GEDCOM)

Copy [`skills/origem-da-familia/assets/modelo-arvore.csv`](skills/origem-da-familia/assets/modelo-arvore.csv) to a folder of your own (say `my-family/`) and open it in Excel or Google Sheets. The rows are already linked: you (`p0`), father (`pF`), mother (`pM`), grandparents (`pFF`, `pFM`, `pMF`, `pMM`) and the eight great-grandparents. Fill in what you know: names (`nome`, `sobrenome`), birth date and place (`nascimento_data`, `nascimento_local`: `20/06/1995`, `1934` or `c. 1869`), baptism, death, marriage, places lived (`residencias`: `1952: São Paulo; 1960: Santo André`) and family stories (`historia_da_familia`). Leave blank what you don't know; rows without a name are skipped. Save as `.csv` or `.xlsx`. If you already keep a tree on FamilySearch, MyHeritage or Ancestry, export a GEDCOM (`.ged`) and use that instead.

### 3. Ask Claude

Open Claude Code in the folder with your file and say what you want, in Portuguese or English:

- "Pesquise a origem da minha família a partir da planilha `minha-arvore.csv`. Quero um relatório com fontes; vídeo depois."
- "I exported my tree from FamilySearch (`familia.ged`). Find out where both sides came from and what those places were like back then."

Or call the skill directly: `/origem-da-familia`.

Claude validates the tree and asks about anything unclear → asks for family stories → researches place by place → shows you the report and asks what's wrong or missing → (if you want the video) writes the script, shows it for approval, synthesizes the narration and renders.

### 4. Read the report critically

Open `relatorio.html` in a browser. Every claim has a confidence badge and numbered citations:

| Badge | Meaning | How the video says it |
|---|---|---|
| documentado (documented) | In a primary source or reliable scholarship | Plain statement |
| provável (probable) | Sources point strongly that way | "provavelmente", "os registros indicam" |
| tradição (tradition) | Told in the family or town, not documented | "segundo a família" |
| especulação (speculative) | Reasonable, but unproven | "talvez", "pode ter sido" |

Read the **open questions** too: they say what the research couldn't answer and which archive probably can (often a name search you can run yourself).

### 5. A note on surnames

In Brazil, **the same surname does not mean the same family**. For centuries surnames were not fixed by law: many came from devotional names (de Jesus, dos Santos, da Conceição) or from former slaveholders, and siblings could carry different surnames. A surname's etymology is interesting context, but your own family's origin only appears by following the records generation by generation. That is why the skill researches **places and periods**, not surnames.

### Phases

Each phase leaves files the next one reads, so the work can stop and resume.

| Phase | What happens | Output |
|---|---|---|
| 0. Intake | The tree is converted and validated; the skill asks for family stories. | `arvore.json` |
| 1. Research | Each place is researched for the family's years there, plus Brazilian and world events and the "other side of the mirror" (who was there before, why people left the old country). | `pesquisa/dossie.json` |
| 2. Report | Findings become a readable report, shown to you for corrections. | `relatorio.html` |
| 3. Story | Scenes are written on one timeline with cross-cuts between branches; the outline is shown to you before narration. | `video/src/data/story.json` |
| 4. Video | Narration is synthesized locally and every line is checked with local speech recognition; the video is rendered and checked for loudness and text jitter. | 1080p and 720p `.mp4` |

## Example: the fictional Exemplo family

[`assets/exemplo/`](skills/origem-da-familia/assets/exemplo) holds an invented family set in real places and dates. The father's line comes from Feltre, in the Veneto, and emigrates in 1891 to a coffee farm near Ribeirão Preto. The mother's line comes from Quixadá, in the backlands of Ceará, and reaches São Paulo in the 1950s. The two lines meet in São Paulo.

```mermaid
flowchart BT
  giovanni["Giovanni<br/>1866, Feltre"] --> antonio
  maria["Maria<br/>~1869, Feltre"] --> antonio
  antonio["Antonio<br/>1899, Ribeirão Preto"] --> pedro
  rosa["Rosa<br/>1902, Ribeirão Preto"] --> pedro
  pedro["Pedro<br/>1930, Ribeirão Preto"] --> marcos
  helena["Helena<br/>1933, Ribeirão Preto"] --> marcos
  jose["José<br/>1893, Quixadá"] --> raimundo
  francisca["Francisca<br/>1898, Quixadá"] --> raimundo
  raimundo["Raimundo<br/>1928, Quixadá"] --> ana
  dores["Maria das Dores<br/>1934, Quixadá"] --> ana
  marcos["Marcos<br/>1962, São Paulo"] --> luana
  ana["Ana<br/>1966, São Paulo"] --> luana
  luana["Luana<br/>1995, São Paulo"]
```

Try the tools on it (no research or voice setup needed):

```bash
SKILL=skills/origem-da-familia
python -I $SKILL/scripts/arvore.py validar $SKILL/assets/exemplo/arvore.json   # validate
python -I $SKILL/scripts/arvore.py origens $SKILL/assets/exemplo/arvore.json   # origin mix: Quixadá 50%, Ribeirão Preto 37.5%, Feltre 12.5%
python -I $SKILL/scripts/arvore.py alvos $SKILL/assets/exemplo/arvore.json     # research targets
python -I $SKILL/scripts/gerar_relatorio.py $SKILL/assets/exemplo/arvore.json - example-report.html
```

The `-` in place of the dossier renders a tree-only report (origins, people, timeline). A full researched dossier and video data for this example family are planned; meanwhile the schemas are in [`references/formatos-de-dados.md`](skills/origem-da-familia/references/formatos-de-dados.md).

## Privacy

Family trees hold the names, dates and places of living people. The skill protects them like this:

- **No names in searches.** Web searches, archive and API queries and image searches contain only place, year and topic. Not even the surname.
- **The voice is generated and checked on your machine.** Piper, Windows/macOS voices and faster-whisper run locally; narration never goes to a cloud voice service.
- **Outputs stay with you.** The report and the video are local files and are not uploaded anywhere unless you ask.
- **Name searches only with your consent.** Passenger lists, archive name indexes, FamilySearch and registry offices are searched by name only if you explicitly allow it, one search at a time. You can also run those searches yourself.

Your tree is processed as part of your conversation with Claude. The rules above keep the data from leaving that conversation for search engines, archives or voice services.

## Repository layout

```text
.claude-plugin/              plugin and marketplace definition
skills/origem-da-familia/
  SKILL.md                   the workflow (the instructions Claude reads)
  references/                research playbook, archives by region, Brazilian historical milestones,
                             story guide, video pipeline, data formats (all in Portuguese)
  scripts/                   spreadsheet and GEDCOM import, tree tool, research tools, report,
                             voice setup, narration check, delivery and QA (Python, cross-platform)
  assets/modelo-arvore.csv   the spreadsheet template
  assets/modelo-video/       the Remotion video project
  assets/exemplo/            the fictional Exemplo family
evals/                       two test cases for `claude plugin eval`
```

## Adapting it to another country

The structure travels well. To make your own version: rewrite `references/arquivos-por-regiao.md` and `references/marcos-historicos-brasil.md` for your country's archives, laws and record types; add an importer if your government issues genealogy documents in a fixed format; pick a local TTS voice in `assets/modelo-video/scripts/`; and translate the UI strings in `scripts/gerar_relatorio.py` and the video's `meta.json`.

## Limits

- It is a research assistant, not an official genealogical record. Check important findings against the sources listed in the report.
- Several archives (Arquivo Nacional, the São Paulo state archive, FamilySearch, Antenati) block automated access, and the Hemeroteca Digital can only be searched through its web form. For those, the skill gives you links to open in your browser.
- Map borders are today's. Dotted routes are representative; when the family's real path isn't documented, the narration says so.
- Piper's voice is good, but it is not a human voice. Listen and pick among the available voices.

## Contributing

Bug reports and pull requests are welcome, especially:
- sources and archives for more Brazilian states and regions (`references/arquivos-por-regiao.md`);
- better guidance on reading Brazilian records (`references/marcos-historicos-brasil.md`);
- more local Portuguese voices.

Never add real family data: examples must be fictional.

## License and credits

Code under the [MIT](LICENSE) license. Original project: [f/family-migration-story](https://github.com/f/family-migration-story) by Fatih Kadir Akın (MIT). This Brazilian adaptation keeps the original license and credit.

Third-party components have their own licenses:
- **Remotion** has its own license: free for individuals and small teams; larger companies need a company license ([remotion.dev/license](https://www.remotion.dev/license)).
- **Piper** (piper-tts) is GPL-3.0, and the pt-BR voices carry their own licenses, listed in each model card ([rhasspy/piper-voices](https://huggingface.co/rhasspy/piper-voices)). Piper is installed separately on your machine and is not distributed with this repository. **faster-whisper** is MIT. **Natural Earth** map data is public domain.
- **Wikimedia Commons images** are used under their own licenses; every video shows author and license on screen and in the closing credits.
