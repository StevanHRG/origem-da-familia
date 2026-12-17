# Pipeline do vídeo

Conteúdo: 1. Preparação · 2. Preencher os dados · 3. Mapa e conferências · 4. Voz · 5. Pré-visualizar e renderizar · 6. Entregar e conferir · 7. Problemas comuns

`$SKILL` abaixo é a pasta desta skill. Os comandos rodam na pasta do projeto de vídeo, salvo indicação. No Windows use `python`; no macOS/Linux, `python3` se `python` não existir.

## 1. Preparação

```bash
python -I $SKILL/scripts/novo_projeto.py <trabalho>/video     # copia assets/modelo-video e roda npm ci (Remotion 4)
python -I $SKILL/scripts/configurar_voz.py                    # uma vez por computador: Piper + faster-whisper no cache
```

Requisitos: Node 20+, ffmpeg/ffprobe, Python 3.10+ e, de preferência, uv (para o ambiente das vozes). Cada voz do Piper tem ~63 MB; o faster-whisper "small" (~0,5 GB) é baixado na primeira conferência; o Remotion baixa um navegador na primeira renderização. Confira o espaço livre antes e deixe pelo menos 5 GB.

O cache fica em `ORIGEM_CACHE` ou `~/.cache/origem-da-familia`. Se o disco principal estiver cheio, defina `ORIGEM_CACHE` para outro disco antes de tudo (no Windows: `setx ORIGEM_CACHE "D:\cache-origem"` e abra um terminal novo; ou ponha em `.claude/settings.json` do projeto, em `"env"`).

O Python das vozes fica em `<cache>/venv/Scripts/python.exe` (Windows) ou `<cache>/venv/bin/python` (macOS/Linux). Abaixo ele aparece como `$VOZ_PY`.

## 2. Preencher os dados

Escreva estes arquivos a partir do dossiê e da história (formatos em `formatos-de-dados.md`):

1. `src/data/meta.json`: idioma (`pt-BR`), textos da interface e o parágrafo dos créditos (fonte dos dados da família, voz, mapa "Natural Earth", "rotas pontilhadas são representativas").
2. `src/data/branches.json`: um ramo por linhagem que você quer colorir (em geral pela origem da linhagem de cada avô ou avó: 2 a 5 ramos).
3. `src/data/places.json`: todo lugar da família (nascimentos, batismos, residências, chegadas) com coordenadas do dossiê (`lugares.py`).
4. `src/data/context.json`: 6 a 15 cidades vizinhas e mares, para orientação. Use `onlyIn` para rótulos que importam numa cena só.
5. `src/data/routes.json`: cada viagem. Para rotas por mar e rotas longas por terra, dê de 8 a 25 pontos que sigam a costa ou a estrada/ferrovia da época, não uma linha reta (uma travessia Gênova–Santos passa pelo Estreito de Gibraltar e desce o Atlântico; não atravessa terra). Marque caminhos exatos desconhecidos com `dotted`.
6. `src/data/zones.json`: só se uma cena precisar de uma área ou linha destacada; senão `[]`.
7. `src/data/story.json`: as cenas.
8. Imagens: escreva `pesquisa/imagens.tsv` (`chave<TAB>File:Titulo.jpg`) e rode
   `python -I $SKILL/scripts/pesquisa/commons_baixar.py ../pesquisa/imagens.tsv public/img src/data/credits.json`.

## 3. Mapa e conferências

```bash
npm run geo      # recorta o Natural Earth em volta de todos os lugares, rotas e câmeras das cenas (+margem)
npm run check    # coerência roteiro <-> dados (lugares, rotas e imagens que faltam, frases longas, timeline velha)
                 # e enquadramento: avisa quando um lugar em foco fica sob o cartão de foto, o cabeçalho, os fatos ou as legendas
```

`npm run geo -- --bbox oeste,sul,leste,norte` força um enquadramento (por exemplo para incluir uma capital distante). As fronteiras do mapa são as de hoje; os créditos devem dizer isso.

## 4. Voz

pt-BR, melhor qualidade local (padrão):
```bash
npm run vo -- --engine piper --voice faber            # vozes: faber, cadu, jeff, edresson; --speed 1.1 deixa mais pausado
```
Sem Piper: vozes do Windows ou do macOS (mais robóticas):
```bash
npm run vo -- --engine windows --voice "Microsoft Maria Desktop"
npm run vo -- --engine say --voice Luciana
```
Depois confira cada frase com o reconhecimento de fala local (Whisper):
```bash
$VOZ_PY -I $SKILL/scripts/conferir_voz.py . --lang pt
```
Para cada frase apontada, reescreva-a (ou mude `--speed`) e rode `npm run vo -- --engine piper --only cena-2`. Depois de editar o texto da narração: `npm run vo -- --engine piper --only <frases alteradas>`; depois de editar só outras coisas: `npm run vo -- --timeline-only`.

## 5. Pré-visualizar e renderizar

Veja quadros parados antes da renderização completa (rápido, pega problemas de layout):
```bash
npx remotion still FamilyStory out/check/s-<n>.jpg --frame=<quadro> --scale=0.5
```
Pegue os quadros em `src/data/timeline.json` (o `from` da cena + ~120): uma cena com cartão de foto, uma com muitos fatos, a cena de origens do fechamento, os créditos. Leia os JPGs e corrija sobreposições, depois:
```bash
npm run render        # out/master.mp4, h264 CRF 18. Leva de ~0,5x a 2x a duração do vídeo, conforme a máquina.
```
Rode renderizações longas em segundo plano. O Remotion Studio (`npm run dev`) é útil quando o usuário quer navegar pelo vídeo ao vivo.

## 6. Entregar e conferir

```bash
python -I $SKILL/scripts/entregar.py out/master.mp4 out/<nome>      # <nome>.mp4 (1080p) + <nome>-720p.mp4, volume -16 LUFS
python -I $SKILL/scripts/qa_video.py out/<nome>.mp4 20 95 240        # volume, silêncios longos, tremor na faixa das legendas
```
Esperado: volume integrado por volta de -16 LUFS; silêncios acima de 3,5 s só nos cartões de capítulo e no fim; PSNR de tremor `inf` (ou > 45 dB) em texto parado.

## 7. Problemas comuns

| sintoma | causa e solução |
|---|---|
| o texto treme ou cintila | os rótulos precisam ficar na camada HTML com `translate3d` (o modelo já faz isso); não leve texto para dentro do SVG nem o escale quadro a quadro |
| o mapa mostra mar vazio na borda | a câmera fica presa ao `geo.json`; amplie com `npm run geo -- --margin 0.3` ou um `--bbox` |
| um rótulo de lugar cobre outro | ajuste `dx`/`dy`/`anchor`, ou torne um deles `minor` / `onlyFar` |
| um lugar fica sob o cartão de foto, o cabeçalho ou os fatos (`npm run check` avisa) | o cartão de foto cobre os 40% da esquerda, o cabeçalho o canto superior esquerdo, os fatos o superior direito. Nas cenas com foto, mova `cam` para oeste para o lugar cair a uns 60% da largura; em cenas com muitos fatos, mova `cam` para o norte para o lugar ficar mais baixo. Confira de novo com `npm run check` e um quadro parado |
| o cartão de foto cobre os fatos | as legendas ficam dentro do cartão; uma imagem por vez e no máximo 6 fatos naquela cena |
| a legenda quebra em 3 linhas | divida a frase no `story.json` (≤ 200 caracteres) |
| a narração está baixa | a cópia de entrega normaliza para -16 LUFS; o master não é normalizado |
| uma frase pronuncia mal um nome | escreva o nome foneticamente no `say` (mantenha a grafia real nos fatos) e sintetize só aquela frase de novo |
| `npm run check` diz que a timeline está velha | o texto mudou depois da síntese: `npm run vo -- --engine … --only <ids>` |
| `Python das vozes não encontrado` | rode `python -I $SKILL/scripts/configurar_voz.py` (com o mesmo `ORIGEM_CACHE`) |
| no Windows, `python3` abre a Microsoft Store | use `python` ou `py`; o atalho `python3` do Windows é só um instalador |
