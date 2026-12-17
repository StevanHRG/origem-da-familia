# Formatos de dados

Conteúdo: 1. arvore.json (entrada) · 2. pesquisa/dossie.json · 3. dados do projeto de vídeo (src/data/*.json) · 4. cenas do story.json

Todos os arquivos são JSON em UTF-8. As chaves ficam em inglês (o código depende delas); os textos ficam em português. Coordenadas são sempre `[longitude, latitude]`.

## 1. arvore.json (a entrada obrigatória)

Gerado por `importar_planilha.py` (a planilha-modelo `assets/modelo-arvore.csv`), por `importar_gedcom.py` (FamilySearch, MyHeritage, Ancestry, Geni, Gramps) ou escrito à mão a partir do que o usuário der (foto de uma árvore manuscrita, certidões, uma mensagem no chat).

```json
{
  "subject": "p0",
  "source": {"type": "planilha | GEDCOM | anotações do usuário", "file": "minha-arvore.csv", "imported": "2026-12-17"},
  "people": [
    {
      "id": "p0",
      "given": "Luana", "surname": "Exemplo Esempio", "sex": "F",
      "relation": "Própria",
      "birth": {"date": "1995-06-20", "place": "São Paulo"},
      "baptism": {"date": "1995-08-13", "place": "Paróquia São Rafael, Mooca, São Paulo"},
      "death": null, "living": true,
      "father": "pF", "mother": "pM",
      "registry": {"province": "SP", "district": "São Paulo", "locality": "Cartório do 26º Subdistrito"},
      "residences": [{"type": "resi", "place": "Campinas", "date": "2018"}],
      "notes": "Livre: o que o usuário contar."
    }
  ],
  "events": [{"type": "marriage", "people": ["pF", "pM"], "date": "1990", "place": "São Paulo"}],
  "oral_history": [{"about": ["pFFFF"], "text": "Vieram da Itália com um baú de madeira.", "from": "tia de Luana, 2026"}],
  "review": []
}
```

Regras que importam depois:
- `id` é qualquer texto único; `father`/`mother` apontam para ids. Pais desconhecidos são `null`. A planilha-modelo usa ids que descrevem o caminho: `pF` pai, `pM` mãe, `pFM` mãe do pai, `pMFF` pai do pai da mãe.
- Datas: `"1903-04-12"` exata, `"1903"` só o ano, `"~1849"` aproximada, `"1849/1851"` entre dois anos.
- `baptism` é opcional. Antes de 1889 costuma ser o único registro do nascimento; quando falta o nascimento, os importadores usam o batismo e anotam em `review`.
- `registry` é onde a pessoa foi registrada (cartório de registro civil, com estado, município e cartório ou distrito), não necessariamente onde alguém morava. É uma pista de pesquisa.
- `residences`: `type` pode ser `resi` (morou), `emig` (saiu de), `immi` (chegou a) ou `natu` (naturalizou-se em).
- `oral_history` é tradição da família. Só entra na história com as palavras de cautela.
- `review` lista o que o importador não conseguiu ler direito; resolva com o usuário antes de pesquisar.

## 2. pesquisa/dossie.json (o resultado da pesquisa)

Um arquivo reúne todo lugar, toda afirmação e toda fonte. O `gerar_relatorio.py` o transforma no relatório HTML, e a história é escrita a partir dele.

```json
{
  "title": "Do Vêneto e do sertão a São Paulo: cem anos da família Exemplo",
  "lang": "pt-BR",
  "summary": "Um parágrafo: o que a pesquisa achou, em palavras simples.",
  "places": {
    "feltre": {
      "name": "Feltre", "qid": "Q…",
      "names": {"it": "Feltre", "vec": "Fèltre", "de": "Feltre"},
      "raw": ["Feltre", "Feltre, Belluno, Itália"],
      "c": [11.907, 46.018],
      "then": "Província de Belluno, Reino da Itália (desde 1866)",
      "now": "Feltre, Belluno, Vêneto, Itália",
      "people": ["pFFFF", "pFFFM"],
      "summary": "Duas ou três frases sobre o lugar nos anos da família."
    }
  },
  "claims": [
    {
      "id": "c1", "place": "feltre", "when": "1891", "topic": "migração",
      "text": "Frase curta e verificável sobre o lugar na época.",
      "confidence": "documented",
      "sources": ["s1"],
      "people": ["pFFFF"]
    }
  ],
  "world": [
    {"date": "1888-05-13", "scope": "country", "text": "A Lei Áurea extingue a escravidão no Brasil.", "sources": ["s2"]}
  ],
  "sources": {
    "s1": {"kind": "paper", "author": "…", "title": "…", "where": "Revista, v(n), páginas", "year": "2019",
           "doi": "10.xxxx/…", "url": "https://…", "accessed": "2026-12-17", "note": "p. 14: o trecho que sustenta a afirmação"}
  },
  "open_questions": ["Em que navio? As listas de bordo de Santos de 1891 estão no acervo do Museu da Imigração (busca por nome, só com autorização)."]
}
```

- `raw` lista todas as grafias usadas em arvore.json para esse lugar; o relatório e o `arvore.py` as unem por ele.
- `confidence`: `documented` (uma fonte primária ou um trabalho acadêmico sólido diz isso), `probable` (inferência forte a partir de fatos documentados, ex.: local do batismo + um núcleo colonial conhecido), `tradition` (memória da família ou local, ou um site sem fontes), `speculative` (um palpite razoável, marcado como tal).
- `kind`: `archive` (dê a notação em `where`), `paper`, `thesis`, `book`, `newspaper`, `census`, `law`, `map`, `image`, `dataset`, `web`, `oral`.
- `note`: a página ou o trecho exato, para quem lê poder conferir.

## 3. Dados do projeto de vídeo (`<projeto>/src/data/`)

| arquivo | o que guarda |
|---|---|
| `meta.json` | `{"lang": "pt-BR", "title": "...", "ui": {"route": "rota representativa", "sources": "Fontes", "publicDomain": "domínio público", "noRestrictions": "sem restrições", "commons": "Wikimedia Commons"}, "sourcesText": "Dados da família: …\nNarração: …"}` |
| `branches.json` | as linhagens e suas cores: `{"veneto": {"label": "Lado paterno · Vêneto", "color": "#7fb1e6"}, …}`. A cor é opcional; uma paleta preenche. |
| `places.json` | lugares da família: `{"feltre": {"n": "Feltre", "c": [11.907, 46.018], "b": "veneto", "dx": 14, "dy": 10, "anchor": "start", "minor": false, "onlyFar": false, "zoomName": "…", "farName": "…"}}` |
| `context.json` | `{"labels": [{"n": "Rio de Janeiro", "c": [-43.2, -22.9], "dx": -14, "dy": -12, "anchor": "end", "minor": false, "onlyIn": ["id-da-cena"], "hideIn": []}], "seas": [{"n": "Oceano Atlântico", "c": [-30.0, -10.0]}]}`: cidades vizinhas para orientação, nunca lugares da família |
| `routes.json` | `[{"id": "genova-santos", "b": "veneto", "pts": [[lon,lat], …], "dotted": true, "boat": true, "bend": 0.2}]`. 2 pontos viram um arco (`bend` define a curvatura); 3 ou mais viram uma curva suave por eles. `dotted` = rota representativa (o caminho exato é desconhecido); `boat` = um navio se move por ela. |
| `zones.json` | áreas destacadas opcionais: `[{"id": "seca", "fill": [[lon,lat]…], "line": [[lon,lat]…], "fillColor": "#e9a25a", "lineColor": "#6fa8dc", "labels": [["Sertão", [-39.5, -5.5], 30]]}]` |
| `credits.json` | escrito por `commons_baixar.py`: `{"chave": {"file": "chave.jpg", "title": "File:…", "author": "…", "license": "CC BY-SA 4.0", "page": "https://commons…", "w": 1800, "h": 1200}}` |
| `geo.json` | escrito por `npm run geo` |
| `timeline.json` | escrito por `npm run vo` |

Os deslocamentos `dx`/`dy` são pixels de tela a partir do ponto; `anchor: "end"` põe o rótulo à esquerda do ponto. Quando dois lugares da família ficam muito perto (dois bairros da mesma cidade), dê `minor: true` a um (só aparece com zoom) e acrescente a cidade com `onlyFar: true`.

## 4. Cenas do story.json

Uma lista de cenas na ordem da tela. Cada cena é uma posição de câmera e de duas a cinco frases narradas.

```json
{
  "id": "travessia",
  "part": "Lado paterno · Vêneto",
  "b": "veneto",
  "years": "1891",
  "title": "Um navio, um baú",
  "cam": [-50.0, -26.0, 15.0, 47.0],
  "cardKick": "Parte II", "card": "A travessia", "cardSub": "1891",
  "places": ["santos"],
  "focus": ["feltre", "santos"],
  "routes": [["genova-santos", 0.15, 0.85]],
  "facts": ["#Gênova → Santos", "Colonos · 1891", "W|13 de maio de 1888 · Lei Áurea"],
  "say": ["Primeira frase da narração.", "Segunda frase."],
  "imgs": [[1, "hospedaria", "Hospedaria de Imigrantes, São Paulo, c. 1900", 2]],
  "origins": [["Quixadá", 50, "ceara"], ["Ribeirão Preto", 37.5, "veneto"], ["Feltre", 12.5, "veneto"]],
  "dur": 6,
  "credits": false
}
```

- `b`: chave do ramo para a cor da etiqueta, dos pontos em foco e dos fatos; `"all"` para cenas de todos.
- `cam`: `[oeste, sul, leste, norte]` do que precisa aparecer. Os fatos empurram a vista para a direita automaticamente; enquadre os lugares, não o texto.
- `places`: lugares que aparecem pela primeira vez nesta cena; ficam no mapa depois. `focus`: lugares que pulsam nesta cena.
- `routes`: `[id, início, fim]`, com início e fim como frações da duração da cena; a rota continua desenhada depois.
- `facts`: etiquetas curtas à direita. `#Título`, texto simples para fatos da família, `W|…` para um evento do mundo ou do país (pílula branca com um globo).
- `say`: frases da narração; cada uma vira um arquivo de áudio e uma legenda. Mantenha cada uma abaixo de ~200 caracteres.
- `imgs`: `[índiceDaFrase, chaveDosCréditos, legenda, quantasFrases?]`: o cartão de foto aparece com aquela frase e fica por `quantasFrases` frases.
- `card*`: um cartão de capítulo no começo da cena (acrescenta ~2 s antes da primeira frase).
- `origins`: barra de origens (porcentagens), normalmente na cena de fechamento.
- `dur`: duração em segundos de uma cena sem narração. A última cena costuma ser `{"id": "fim", "credits": true, "dur": 9, "say": [], …}`.
