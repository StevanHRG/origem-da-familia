# Origem da Família

[English](README.md) · **Português (Brasil)**

**Dê a sua árvore genealógica ao Claude: ele pesquisa cada lugar onde seus antepassados viveram, na época em que viveram lá, escreve um relatório com fontes e conta a migração da sua família num vídeo com mapa animado e narração em português.**

`origem-da-familia` é uma *skill* e um *plugin* para o [Claude Code](https://code.claude.com). É a adaptação para o Brasil do projeto [family-migration-story](https://github.com/f/family-migration-story), de Fatih Kadir Akın, feito originalmente para famílias turcas. Aqui tudo foi refeito para a genealogia brasileira: fontes, arquivos, leis, registros, voz e scripts que rodam no Windows.

Aceita como entrada:
- uma **planilha** (modelo pronto para Excel ou Google Planilhas: você, seus pais, avós e bisavós);
- um arquivo **GEDCOM** exportado do FamilySearch, MyHeritage, Ancestry ou Geni;
- ou simplesmente uma **lista digitada** no chat ("minha avó nasceu em Quixadá em 1934…").

## O que ele produz

1. **Dossiê de pesquisa** (`pesquisa/dossie.json`): cada lugar onde a família viveu é pesquisado nos anos em que ela esteve lá. As fontes incluem censos (1872, 1890, 1920, 1940…), jornais da Hemeroteca Digital, o histórico e a formação administrativa de cada município no IBGE (quando virou município, de onde se desmembrou, nomes antigos), o Arquivo Nacional, registros paroquiais pelo catálogo do FamilySearch, teses e artigos (SciELO, BDTD, OpenAlex, Crossref), livros digitalizados (Internet Archive, HathiTrust) e os arquivos dos países de origem (Antenati na Itália, DigitArq em Portugal, PARES na Espanha). Cada achado vem com a fonte e um grau de confiança.
2. **Relatório HTML** (`relatorio.html`), com:
   - a distribuição das origens da família;
   - as pessoas, geração por geração;
   - cada lugar na época e hoje;
   - uma linha do tempo que junta a família e os acontecimentos do Brasil e do mundo;
   - perguntas em aberto (e onde procurar as respostas);
   - a bibliografia.
3. **Vídeo com mapa** (`video/out/*.mp4`), feito com [Remotion](https://www.remotion.dev):
   - os lados materno e paterno contados numa linha do tempo só, intercalados ("enquanto isso, no sertão…");
   - as rotas de migração desenhadas no mapa, com fotos de época;
   - leis e acontecimentos (Abolição, Grande Naturalização, secas, Estado Novo…) entrando na história;
   - narração em português gerada no seu computador com o [Piper](https://github.com/OHF-Voice/piper1-gpl), sem mandar nada para a nuvem.

## O que mudou em relação ao original

| | Original (turco) | Esta versão (Brasil) |
|---|---|---|
| Entrada | PDF de genealogia do governo turco (e-Devlet), GEDCOM | Planilha-modelo (CSV/XLSX), GEDCOM com batismos (CHR/BAPM), lista digitada |
| Fontes | Arquivo otomano, anuários (salname), DergiPark | Hemeroteca Digital, IBGE, Arquivo Nacional, Museu da Imigração, FamilySearch por lugar, BDTD, SciELO, Antenati, DigitArq, PARES, SlaveVoyages |
| Contexto histórico | Guerras dos Bálcãs, troca de populações de 1923, Lei do Sobrenome de 1934 | Linha do tempo de leis e eventos brasileiros (registro civil de 1889, Lei Áurea, Grande Naturalização, secas, Estado Novo…) e um guia para ler registros brasileiros |
| Voz | yazgi-tts (turco) | Piper pt-BR (vozes faber, cadu, jeff, edresson), vozes do Windows ou do macOS |
| Sistema | macOS (scripts zsh) | Windows, macOS e Linux (scripts em Python) |
| Exemplo | Família fictícia de Salônica e Of | Família fictícia do Vêneto e de Quixadá, que se encontra em São Paulo |

## Modelo recomendado: Claude Opus 5.5, effort `xhigh`

É um trabalho longo, de muitas etapas: o Claude lê dezenas de fontes, faz centenas de chamadas de ferramentas, gradua os achados e depois monta e confere a história e o vídeo. O melhor resultado sai com o **Claude Opus 5.5** e effort **xhigh**:

```bash
claude --model claude-opus-5-5 --effort xhigh
```

Numa sessão aberta: `/model claude-opus-5-5` e depois `/effort xhigh`. A própria skill já pede esse modelo e esse effort quando você a chama com `/origem-da-familia`. Se sua conta não tiver esse modelo, use o mais forte que tiver.

## Instalação

No terminal:

```bash
claude plugin marketplace add StevanHRG/origem-da-familia
claude plugin install origem-da-familia@origem-da-familia
```

Ou numa sessão do Claude Code:

```text
/plugin marketplace add StevanHRG/origem-da-familia
/plugin install origem-da-familia@origem-da-familia
```

Depois reinicie o Claude Code ou digite `/reload-plugins`. Para atualizar: `claude plugin update origem-da-familia@origem-da-familia`.

Se preferir só a pasta da skill, sem o sistema de plugins:

```bash
git clone https://github.com/StevanHRG/origem-da-familia.git
cp -R origem-da-familia/skills/origem-da-familia ~/.claude/skills/
```

### Requisitos

| Para quê | O que precisa |
|---|---|
| Tudo | Claude Code atualizado, com busca na web ligada |
| Pesquisa e relatório | Python 3.10+ (só a biblioteca padrão) |
| Vídeo | Node.js 20+, ffmpeg/ffprobe, [uv](https://docs.astral.sh/uv/) e uns 5 GB livres |

No Windows, use `python` (o `python3` do Windows só abre a Microsoft Store). Os modelos do vídeo (vozes do Piper de ~63 MB cada, o faster-whisper de ~0,5 GB para conferir a narração e o navegador do Remotion) são baixados uma vez, no primeiro uso. Se o disco C: estiver cheio, guarde esse cache em outro disco:

```powershell
setx ORIGEM_CACHE "D:\cache-origem"
```

(feche e abra o terminal depois). Funciona no Windows, no macOS e no Linux.

## Passo a passo: pesquisando a sua família

### 1. Junte o que você já tem

Comece por você e suba geração por geração. Os documentos brasileiros ajudam muito:

- **Sua certidão de nascimento** traz o nome dos seus pais e, nas certidões mais novas, também o dos seus **avós**.
- A **certidão de casamento dos seus pais** e dos seus avós traz idade, naturalidade ("natural de…") e o nome dos pais de cada noivo. Peça a **certidão de inteiro teor** no cartório: ela copia o registro completo, com mais informações que a certidão comum.
- **Converse com os mais velhos.** Pergunte onde cada avô e bisavô nasceu, em que ano, se a família veio de outro país ou de outro estado, e o que se conta sobre isso (um navio, uma seca, um baú, uma fazenda). Essas histórias também entram na pesquisa, marcadas como "tradição da família".
- Antes de 1889 não havia registro civil obrigatório: o registro de nascimento era o **batismo**, na paróquia. O [FamilySearch](https://www.familysearch.org) (gratuito) tem milhões de batismos, casamentos e óbitos brasileiros digitalizados. Lá você mesmo pode buscar pelos nomes da sua família.

Não precisa ter tudo. Com os locais e anos de nascimento de pais e avós já dá para fazer uma boa pesquisa; cada bisavô a mais abre um capítulo novo.

### 2. Preencha a planilha (ou exporte um GEDCOM)

Copie [`skills/origem-da-familia/assets/modelo-arvore.csv`](skills/origem-da-familia/assets/modelo-arvore.csv) para uma pasta sua (por exemplo `minha-familia/`) e abra no Excel ou no Google Planilhas. As linhas já vêm ligadas entre si: você (`p0`), pai (`pF`), mãe (`pM`), avós (`pFF`, `pFM`, `pMF`, `pMM`) e os 8 bisavós. Preencha o que souber:

| coluna | exemplo |
|---|---|
| `nome`, `sobrenome` | Maria das Dores · Exemplo |
| `nascimento_data` | `20/06/1995`, `1934` ou `c. 1869` (aproximada) |
| `nascimento_local` | Quixadá (cidade; acrescente o estado ou país se houver dúvida: "Feltre, Itália") |
| `batismo_data`, `batismo_local` | úteis para quem nasceu antes de 1889 |
| `falecimento_data`, `falecimento_local` | se já faleceu |
| `casamento_data`, `casamento_local` | na linha de um dos cônjuges |
| `residencias` | `1952: São Paulo; 1960: Santo André` |
| `historia_da_familia` | "Veio do Ceará de pau de arara em 1952" |

Deixe em branco o que não souber; linhas sem nome são ignoradas. Salve como `.csv` ou `.xlsx`. Se você já tem árvore no FamilySearch, MyHeritage ou Ancestry, exporte como GEDCOM (`.ged`) e use esse arquivo.

### 3. Peça a pesquisa ao Claude

Abra o Claude Code na pasta onde está a planilha e escreva o que você quer. Exemplos:

- "Pesquise a origem da minha família a partir da planilha `minha-arvore.csv`. Quero um relatório com fontes; vídeo depois."
- "Exportei minha árvore do FamilySearch (`familia.ged`). Descubra de onde vieram os dois lados e como eram esses lugares na época."
- "Meu avô veio de Portugal nos anos 50 e a família da minha mãe é do sertão de Pernambuco. Tenho só estes nomes e anos de nascimento: … Faz um vídeo da nossa migração."

Ou chame a skill direto: `/origem-da-familia`.

O Claude vai: validar a árvore e perguntar o que estiver confuso → perguntar se há histórias de família → pesquisar lugar por lugar → mostrar o relatório e perguntar se algo está errado → (se você quiser) escrever o roteiro do vídeo, mostrar para você aprovar, gerar a narração e renderizar.

### 4. Leia o relatório com olhar crítico

Abra `relatorio.html` no navegador. Cada afirmação tem um selo de confiança e números que levam às fontes:

| Selo | O que significa | Como o vídeo fala |
|---|---|---|
| documentado | Está numa fonte primária ou num trabalho acadêmico confiável | Afirmação direta |
| provável | As fontes apontam fortemente nessa direção | "provavelmente", "os registros indicam" |
| tradição | A família ou a cidade conta, mas não foi documentado | "segundo a família" |
| especulação | Razoável, mas sem prova | "talvez", "pode ter sido" |

Leia também as **perguntas em aberto**: elas dizem o que a pesquisa não conseguiu responder e em que arquivo procurar (muitas vezes uma busca por nome que você mesmo pode fazer).

### 5. Um aviso sobre sobrenomes

No Brasil, **mesmo sobrenome não quer dizer mesma família**. Durante séculos os sobrenomes não foram fixados por lei: muitos vinham de devoção (de Jesus, dos Santos, da Conceição) ou de antigos senhores, e irmãos podiam ter sobrenomes diferentes. A etimologia de um sobrenome é um contexto interessante, mas a origem da *sua* família só aparece seguindo os documentos, geração por geração. Por isso a skill pesquisa **lugares e épocas**, não sobrenomes.

### Etapas

Cada etapa deixa arquivos que a próxima lê; dá para parar e continuar de onde parou.

| Etapa | O que acontece | Saída |
|---|---|---|
| 0. Entrada | A árvore é convertida e validada. A skill pergunta pelas histórias da família. | `arvore.json` |
| 1. Pesquisa | Cada lugar é pesquisado nos anos em que a família esteve lá. Entram também os eventos do Brasil e do mundo e o "outro lado do espelho" (quem estava lá antes, por que se saía da terra de origem). | `pesquisa/dossie.json` |
| 2. Relatório | Os achados viram um relatório legível. Ele é mostrado a você para correções. | `relatorio.html` |
| 3. História | As cenas são escritas: uma linha do tempo só, com transições entre os ramos. O roteiro é mostrado a você antes da narração. | `video/src/data/story.json` |
| 4. Vídeo | A narração é gerada no computador e cada frase é conferida com reconhecimento de fala local. O vídeo é renderizado e o volume e a estabilidade do texto são conferidos. | `.mp4` em 1080p e 720p |

## Exemplo: a família Exemplo (fictícia)

Em [`assets/exemplo/`](skills/origem-da-familia/assets/exemplo) há uma família inventada, em lugares e datas reais. O lado paterno vem de Feltre, no Vêneto, e emigra em 1891 para uma fazenda de café perto de Ribeirão Preto. O lado materno vem de Quixadá, no sertão do Ceará, e chega a São Paulo nos anos 1950. As duas linhas se encontram em São Paulo.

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

Teste as ferramentas nele (sem pesquisa nem voz configurada):

```bash
SKILL=skills/origem-da-familia
python -I $SKILL/scripts/arvore.py validar $SKILL/assets/exemplo/arvore.json   # valida
python -I $SKILL/scripts/arvore.py origens $SKILL/assets/exemplo/arvore.json   # origens: Quixadá 50%, Ribeirão Preto 37,5%, Feltre 12,5%
python -I $SKILL/scripts/arvore.py alvos $SKILL/assets/exemplo/arvore.json     # alvos de pesquisa
python -I $SKILL/scripts/gerar_relatorio.py $SKILL/assets/exemplo/arvore.json - relatorio-exemplo.html
```

O `-` no lugar do dossiê gera um relatório só com a árvore (origens, pessoas, linha do tempo). Um dossiê pesquisado e os dados de vídeo completos desta família de exemplo estão planejados; enquanto isso, os formatos estão em [`references/formatos-de-dados.md`](skills/origem-da-familia/references/formatos-de-dados.md).

## Privacidade

Árvores genealógicas têm nomes, datas e lugares de pessoas vivas. A skill protege isso assim:

- **Nada de nomes nas buscas.** Buscas na web, consultas a arquivos e APIs e buscas de imagens levam só lugar, ano e tema. Nem o sobrenome.
- **A voz é gerada e conferida no seu computador.** Piper, vozes do Windows/macOS e faster-whisper rodam localmente; a narração não vai para nenhum serviço de voz na nuvem.
- **Os resultados ficam com você.** Relatório e vídeo são arquivos locais; não são enviados a lugar nenhum se você não pedir.
- **Busca por nome só com a sua autorização.** Listas de passageiros, índices de arquivos, FamilySearch e cartórios só são consultados por nome se você permitir explicitamente, uma busca por vez. Você também pode fazer essas buscas por conta própria.

Sua árvore é processada como parte da conversa com o Claude. As regras acima garantem que os dados não saiam dessa conversa para buscadores, arquivos ou serviços de voz.

## Estrutura

```text
.claude-plugin/              definição do plugin e do marketplace
skills/origem-da-familia/
  SKILL.md                   o fluxo de trabalho (as instruções que o Claude lê)
  references/                roteiro de pesquisa, arquivos por região, marcos históricos do Brasil,
                             guia da história, pipeline do vídeo, formatos de dados
  scripts/                   importar planilha e GEDCOM, ferramenta da árvore, pesquisa, relatório,
                             voz, conferência da voz, entrega e controle de qualidade
  assets/modelo-arvore.csv   a planilha-modelo
  assets/modelo-video/       o projeto de vídeo Remotion
  assets/exemplo/            a família fictícia Exemplo
evals/                       dois casos de teste para `claude plugin eval`
```

## Limites

- É um assistente de pesquisa, não um registro genealógico oficial. Confira os achados importantes nas fontes indicadas no relatório.
- Vários acervos (Arquivo Nacional, Arquivo Público de SP, FamilySearch, Antenati) bloqueiam acesso automatizado, e a Hemeroteca Digital só busca por formulário. Para esses, a skill dá os links para você abrir no navegador.
- As fronteiras do mapa são as de hoje. Rotas pontilhadas são representativas; se o caminho real da família não está documentado, a narração diz isso.
- A voz do Piper é boa, mas não é uma voz humana. Ouça e escolha entre as vozes disponíveis.

## Contribuições

Relatos de erro e pull requests são bem-vindos, principalmente:
- fontes e arquivos de outras regiões e estados (`references/arquivos-por-regiao.md`);
- melhorias na leitura de registros brasileiros (`references/marcos-historicos-brasil.md`);
- novas vozes locais em português.

Nunca inclua dados de famílias reais: exemplos devem ser fictícios.

## Licença e créditos

Código sob licença [MIT](LICENSE). Projeto original: [f/family-migration-story](https://github.com/f/family-migration-story), de Fatih Kadir Akın (MIT). Esta adaptação brasileira mantém a licença e o crédito do original.

Componentes de terceiros têm suas próprias licenças:
- **Remotion** tem licença própria: gratuita para pessoas físicas e equipes pequenas; empresas maiores precisam de licença ([remotion.dev/license](https://www.remotion.dev/license)).
- **Piper** (piper-tts) é GPL-3.0 e as vozes pt-BR têm licenças próprias, indicadas nos cartões de cada modelo ([rhasspy/piper-voices](https://huggingface.co/rhasspy/piper-voices)). O Piper é instalado à parte, no seu computador; não é distribuído com este repositório. **faster-whisper** é MIT. Os dados de mapa do **Natural Earth** são de domínio público.
- **Imagens do Wikimedia Commons** são usadas com suas próprias licenças; cada vídeo mostra autor e licença na tela e nos créditos finais.
