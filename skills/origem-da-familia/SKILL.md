---
name: origem-da-familia
description: Transforma dados de árvore genealógica (planilha, GEDCOM exportado do FamilySearch/MyHeritage/Ancestry/Geni, certidões ou uma lista digitada de ancestrais) numa história da família pesquisada a fundo, em português do Brasil. O local de nascimento de cada ancestral é pesquisado na sua própria época em arquivos históricos, censos, jornais da Hemeroteca Digital, registros paroquiais e trabalhos acadêmicos; os achados vão para um relatório HTML com fontes e graus de confiança, e o resultado vira um documentário narrado num mapa animado (Remotion, voz pt-BR local com Piper). Use esta skill sempre que alguém compartilhar uma árvore genealógica, nomes e locais de nascimento de avós e bisavós, ou quiser saber de onde a família veio, como eram as cidades e aldeias dos antepassados, por que migraram (imigração italiana, portuguesa, espanhola, alemã, japonesa, sírio-libanesa, retirantes da seca, migração nordestina, êxodo rural), ou quiser um relatório, uma história, uma animação em mapa ou um vídeo da família, mesmo que diga só "pesquise minha árvore genealógica", "de onde vem minha família", "origem dos meus antepassados" ou "research my family tree".
model: claude-opus-5-5
effort: xhigh
---

# Origem da família

De uma árvore genealógica para (1) um dossiê de pesquisa com fontes, (2) um relatório HTML e (3) um vídeo narrado num mapa. Cada fase produz arquivos que a próxima lê, então o trabalho pode parar e continuar de qualquer fase.

```
<trabalho>/
  arvore.json                fase 0: a família, normalizada
  pesquisa/alvos.json        fase 1: lugares x anos a pesquisar
  pesquisa/dossie.json       fase 1: lugares, afirmações, eventos do mundo, fontes
  pesquisa/imagens.tsv       fase 1: imagens do Commons para o vídeo
  relatorio.html             fase 2
  video/                     fases 3-4: projeto Remotion (story.json + dados + narração)
  video/out/<nome>.mp4       fase 4: entregas em 1080p e 720p
```

`$SKILL` é a pasta desta skill. Os scripts são Python 3 / Node, sem zsh; funcionam em Windows, macOS e Linux. Rode Python com `-I`. No Windows o comando é `python` (o `python3` do Windows abre a Microsoft Store); no macOS/Linux, `python3` se `python` não existir.

## Privacidade: os nomes ficam neste computador

Árvores genealógicas têm nomes, datas e lugares de pessoas reais, algumas vivas.
- Buscas, chamadas de API, páginas abertas e buscas de imagens contêm **só lugares, anos e temas**, nunca o nome de uma pessoa (nem o sobrenome). Os scripts de pesquisa foram feitos assim; mantenha suas buscas WebSearch/WebFetch iguais.
- A síntese de voz e o reconhecimento de fala rodam no computador (Piper, vozes do Windows ou do macOS, faster-whisper). Não mande a narração para um serviço de voz na nuvem.
- O relatório e o vídeo contêm nomes da família. Mantenha-os como arquivos locais; publique ou envie só se o usuário pedir.
- Buscas por nome (FamilySearch, listas de passageiros, índices de arquivos, cartórios, origem de sobrenome) exigem autorização explícita do usuário antes. Veja o fim de `references/arquivos-por-regiao.md`. O usuário sempre pode fazer essas buscas ele mesmo; ensine como.

## Fase 0: Entrada

1. Coloque a árvore em `arvore.json` (formato: `references/formatos-de-dados.md` §1):
   - Planilha (o caminho mais fácil para quem está começando): o usuário preenche uma cópia de `$SKILL/assets/modelo-arvore.csv` (abre no Excel ou no Google Planilhas; pode salvar como .csv ou .xlsx), depois `python -I $SKILL/scripts/importar_planilha.py minha-arvore.csv arvore.json`
   - GEDCOM: `python -I $SKILL/scripts/importar_gedcom.py familia.ged arvore.json [--subject @I12@]`
   - qualquer outra coisa (foto de uma árvore escrita à mão, certidões, texto): escreva o JSON à mão, uma pessoa por entrada com os vínculos `father`/`mother`.
2. `python -I $SKILL/scripts/arvore.py validar arvore.json`, depois `resumo` para ver as gerações. Resolva com o usuário os itens de `review` e os ERROS; AVISOS de idades improváveis entre pais e filhos costumam ser artefatos de registro que vale mencionar.
3. Pergunte o que não está nos dados e só a família sabe: de onde diziam que vieram, um navio, um baú, uma seca, por que se mudaram, como chegou o sobrenome. Registre em `oral_history`. Uma pergunta curta basta; não trave o trabalho por isso.
4. Se a árvore tiver poucas gerações, diga ao usuário como conseguir mais (certidões de inteiro teor dos pais e avós, que trazem os nomes dos avós; registros paroquiais; FamilySearch) e siga com o que houver.
5. Combine as entregas e o idioma. O padrão é o relatório mais o vídeo, em português do Brasil, com narração pelo Piper.

## Fase 1: Pesquisa profunda (o coração do trabalho)

Leia `references/roteiro-de-pesquisa.md` antes de começar, `references/arquivos-por-regiao.md` para as regiões envolvidas e `references/marcos-historicos-brasil.md` para leis, datas e a leitura de registros brasileiros.

1. `python -I $SKILL/scripts/arvore.py alvos arvore.json pesquisa/alvos.json` lista cada lugar com os anos em que a família esteve lá.
2. Para cada lugar, na ordem em que a família viveu neles:
   - `python -I $SKILL/scripts/pesquisa/lugares.py "<lugar>"`: identidade, coordenadas, nomes em outras línguas, histórico administrativo.
   - Lugares no Brasil: `python -I $SKILL/scripts/pesquisa/ibge.py "<município ou distrito>" [--uf SP]`: histórico do IBGE e formação administrativa (de que município era distrito, quando se emancipou, nomes antigos dos distritos). Cite a fonte que o próprio IBGE indica.
   - `python -I $SKILL/scripts/pesquisa/artigos.py "<lugar> <tema>" "<nome antigo> <época>" …`: artigos, teses e dissertações (OpenAlex, Crossref e BDTD; cobre boa parte da SciELO). Se o OpenAlex der limite (429), siga com os outros resultados ou peça ao usuário uma chave gratuita em `OPENALEX_API_KEY`.
   - `python -I $SKILL/scripts/pesquisa/arquivos.py "<busca>" --links`: livros, almanaques e fotos digitalizados, mais links para acervos sem API (Hemeroteca Digital, Arquivo Nacional, IBGE, FamilySearch por lugar, Antenati, DigitArq, PARES…).
   - WebSearch e WebFetch para o que as APIs não cobrem. Leia as fontes na língua local e os PDFs, e cite as páginas.
   - Responda às dez perguntas do roteiro e escreva cada achado como uma afirmação com fontes e grau de confiança em `pesquisa/dossie.json`.
3. Monte a espinha de eventos do mundo e do país (10 a 20 eventos datados que tocam os lugares da família) e o "outro lado do espelho" de cada migração (quem estava lá antes, quem foi substituído, por que se saía da terra de origem).
4. Imagens: `python -I $SKILL/scripts/pesquisa/commons_buscar.py 6 "<lugar> 1900" …` → escolha imagens de época com licença livre que mostrem mesmo o lugar, e liste-as em `pesquisa/imagens.tsv`.
5. Com mais de ~6 lugares, pesquise grupos de lugares em subagentes paralelos (instruções no roteiro, §9), depois junte e confira os resultados.

## Fase 2: Relatório

`python -I $SKILL/scripts/gerar_relatorio.py arvore.json pesquisa/dossie.json relatorio.html`

Mostra a distribuição das origens, as pessoas por geração, cada lugar na época e hoje com afirmações graduadas e citadas, uma linha do tempo da família e do mundo, perguntas em aberto e a bibliografia. Corrija todo aviso de "afirmações sem fonte". Mostre o relatório e os achados mais surpreendentes ao usuário e pergunte se há algo errado ou faltando antes de escrever a história. Explique o que cada grau de confiança quer dizer e quais perguntas em aberto ele mesmo pode resolver (e onde).

## Fase 3: História

Leia `references/guia-da-historia.md`. Escreva as cenas em `video/src/data/story.json` (esquema: `formatos-de-dados.md` §4): uma linha do tempo intercalando todos os ramos, acontecimentos da vida, o mundo dentro de casa, palavras de cautela para tudo abaixo de `documented`, cartões de capítulo, uma cena de fechamento com `origins` (`arvore.py origens`) e uma cena de créditos. Mostre ao usuário o roteiro (ano, título, uma linha por cena) antes da síntese de voz.

## Fase 4: Vídeo

Leia `references/pipeline-de-video.md`. Em resumo:
```bash
python -I $SKILL/scripts/novo_projeto.py <trabalho>/video
python -I $SKILL/scripts/configurar_voz.py                    # uma vez por computador
# preencha video/src/data/*.json e baixe as imagens com commons_baixar.py
npm run geo && npm run check
npm run vo -- --engine piper --voice faber                    # ou --engine windows / --engine say
$VOZ_PY -I $SKILL/scripts/conferir_voz.py . --lang pt         # $VOZ_PY: o Python do cache (ver pipeline-de-video.md §1)
npx remotion still FamilyStory out/check/a.jpg --frame=<n> --scale=0.5   # olhe antes de renderizar
npm run render
python -I $SKILL/scripts/entregar.py out/master.mp4 out/<nome>
python -I $SKILL/scripts/qa_video.py out/<nome>.mp4
```

Olhe quadros parados das cenas mais carregadas (cartão de foto com fatos, a barra de origens, os créditos) antes da renderização completa. Depois mande o arquivo 720p (tamanho de celular), mencione o de 1080p e diga o que não foi verificado, como a naturalidade da voz, que é decisão do usuário.

## Exemplo

`assets/exemplo/arvore.json` é uma pequena família fictícia em quatro gerações (duas linhagens: Feltre, no Vêneto → Santos → Ribeirão Preto → São Paulo, e Quixadá, no Ceará → São Paulo; as pessoas são inventadas). Use-a como modelo do formato da árvore e para testar as ferramentas:
```bash
python -I $SKILL/scripts/arvore.py validar $SKILL/assets/exemplo/arvore.json
python -I $SKILL/scripts/arvore.py origens $SKILL/assets/exemplo/arvore.json
python -I $SKILL/scripts/arvore.py alvos $SKILL/assets/exemplo/arvore.json
python -I $SKILL/scripts/gerar_relatorio.py $SKILL/assets/exemplo/arvore.json - relatorio-exemplo.html
```
O `-` no lugar do dossiê gera o relatório só com a árvore (origens, pessoas, linha do tempo). Os formatos do dossiê e dos dados do vídeo estão em `references/formatos-de-dados.md`.

## Lições de uso real

- As pessoas querem os ramos **intercalados no tempo**, com transições do tipo "enquanto isso…" e acontecimentos da vida (casamentos, nascimentos), não uma linhagem depois da outra.
- Tela parada parece morta. Toda cena deve se mover: a câmera deslizando, uma rota se desenhando, uma foto num zoom lento. O modelo faz isso; não deixe as cenas virarem só texto.
- O texto não pode tremer. Os rótulos vivem numa camada HTML movida com transformações subpixel; não os leve para o SVG.
- Detalhes concretos (a história de um navio, quantas pessoas passaram pela hospedaria, um açude, um museu) são o que fica na memória. Ache-os na pesquisa e indique o grau de certeza com honestidade.
- O local do registro revela história de povoamento: alguém nascido no exterior e batizado ou registrado numa colônia brasileira aponta para a história de chegada daquela colônia.
- No Brasil, mesmo sobrenome não é mesma família. Sobrenomes foram adotados livremente, mudavam entre irmãos e gerações, e muitos vêm de devoção (de Jesus, dos Santos, da Conceição) ou de antigos senhores. Nunca afirme descendência de uma família famosa só pelo sobrenome; trate a etimologia do sobrenome como contexto, não como prova.
- Vários acervos recusam acesso automatizado (Arquivo Nacional/SIAN, APESP, Antenati, PARES, páginas do FamilySearch), e a Hemeroteca Digital só busca por formulário. Dê os links para o usuário abrir no navegador, ou use o navegador embutido se ele estiver acompanhando; nunca tente contornar o bloqueio (por exemplo imitando um navegador).
- Não presuma a rota de uma migração: o porto de embarque, o navio e o caminho até o interior variavam. Desenhe a rota documentada típica, marque-a como representativa e diga na narração que o caminho exato da família não é conhecido.
- Cartões de foto esconderam um lugar da família nos testes. O `npm run check` aponta isso; corrija a `cam` antes de renderizar em vez de descobrir nos quadros parados.
- No Windows, o disco do sistema costuma estar cheio; defina `ORIGEM_CACHE` para outro disco antes de `configurar_voz.py`.
