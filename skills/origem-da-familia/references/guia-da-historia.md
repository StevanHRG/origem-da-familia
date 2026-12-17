# Como escrever a história

Conteúdo: 1. O que faz funcionar · 2. Estrutura · 3. Frases da narração · 4. Dizer o quanto temos certeza · 5. Elementos na tela · 6. Imagens · 7. Duração · 8. Notas para a narração em pt-BR · 9. Revisão com o usuário

O vídeo é um documentário sobre a própria família de quem assiste, contado num mapa em movimento. A pesquisa dá os fatos; a história decide a ordem, a voz e o sentimento.

## 1. O que faz funcionar

Estes pontos vieram do retorno de usuários sobre versões anteriores e valem em geral:

- **Uma só linha do tempo, todos os ramos intercalados.** Não conte o lado da mãe e depois o do pai. Avance pelos anos e alterne entre as linhagens: *"1915. Enquanto a seca esvazia o sertão de Quixadá, a família do seu avô paterno colhe café perto de Ribeirão Preto…"*. As transições ("enquanto isso…", "no mesmo inverno, três mil quilômetros ao sul…") é que fazem parecer uma família só.
- **Acontecimentos da vida, não só lugares.** Nascimentos, casamentos, uma criança que morreu cedo, uma viuvez, um segundo casamento, a partida, a chegada, uma naturalização. "Casaram-se; em um ano nasceu o primeiro filho" é a espinha em que a história se pendura. Deduza casamentos pelo nascimento do primeiro filho e diga "em 1925 já estavam casados".
- **O mundo dentro de casa.** Cada capítulo liga momentos da família ao que acontecia no país e no mundo: uma seca, uma lei que mudou a cidadania deles, uma crise que derrubou o preço do café, uma guerra no país de origem. Use a espinha de eventos do dossiê, com datas exatas.
- **Detalhes concretos e específicos.** O nome de um navio e a história dele, o café da fazenda, o baú que trouxeram, quantas pessoas passaram pela hospedaria naquele ano, o museu que existe ali hoje. Um detalhe concreto por cena vale mais que três frases gerais.
- **Drama a partir dos fatos, não de adjetivos.** O que estava em jogo é real (uma seca, uma travessia de semanas, recomeçar sem falar a língua). Diga isso com simplicidade e deixe o fato pesar. Sem diálogos inventados, sem sentimentos inventados apresentados como fato ("ela chorou"); você pode convidar quem assiste a imaginar ("pense numa criança de 9 anos naquele convés").
- **Segunda pessoa.** Fale com a pessoa principal: "seu trisavô", "a cidade da sua avó". Em português use "você" e o parentesco ("seu bisavô Antonio", "a mãe da sua mãe"), a menos que o usuário prefira outra forma.
- **Algo sempre se move.** O mapa desliza e voa; rotas se desenham; fotos fazem um zoom lento. Planeje cada cena com uma rota, um lugar novo ou uma foto.

## 2. Estrutura

Arco típico para 4 ou 5 gerações (ajuste à família):

1. **Abertura** (1 cena): a pessoa mais antiga conhecida, o lugar, o país ou império em que vivia. Um cartão de capítulo para a parte I.
2. **Raízes** (3 a 6 cenas): o lugar mais antigo de cada linhagem, intercalados por ano. Como era o lugar (população, economia), os primeiros casamentos e nascimentos.
3. **Ruptura** (4 a 8 cenas): as crises, secas, guerras, leis ou ondas de emigração que moveram a família, cada uma com sua rota no mapa. É o núcleo dramático; dê tempo às viagens.
4. **Recomeço** (3 a 5 cenas): a chegada, a fazenda, a colônia ou a cidade nova, o outro lado do espelho (quem estava ali antes, quem foi substituído), os primeiros nascimentos no lugar novo.
5. **Encontro** (2 a 4 cenas): as linhagens se cruzam: casamentos entre ramos, a mudança para a cidade, o nascimento e o casamento dos pais.
6. **Hoje** (1 ou 2 cenas): o nascimento da pessoa principal; depois uma cena de fechamento com todos os lugares acesos (`all: true`), todas as rotas visíveis e a barra de origens (`origins`, de `arvore.py origens`).
7. **Créditos** (1 cena, `credits: true`): fontes, voz, dados do mapa, créditos das fotos.

Cartões de capítulo (`cardKick`, `card`, `cardSub`) em 3 a 5 viradas: "Parte I · Do Vêneto ao café · 1866-1899".

## 3. Frases da narração

- 2 a 5 frases por cena, cada uma com uma frase ou duas curtas, abaixo de ~200 caracteres (uma legenda, duas linhas na tela).
- A primeira frase da cena situa: ano, lugar, quem. A última passa para a próxima cena ou fecha numa imagem.
- Prefira verbos e números a adjetivos. Leia em voz alta: se a frase precisa de fôlego no meio, divida.
- Lugares: use o nome que a família usava e dê o nome atual uma vez ("Desterro, hoje Florianópolis").
- Nomes de pessoas: só o prenome e o parentesco ("Giovanni, seu trisavô"), que é como as famílias falam.
- Evite várias datas numa frase; uma data por frase.

## 4. Dizer o quanto temos certeza

Ajuste as palavras ao grau de confiança da afirmação no dossiê. Isso mantém a história honesta sem deixá-la seca:

| confiança | português | inglês |
|---|---|---|
| documented (documentado) | (afirmação direta) | (plain statement) |
| probable (provável) | "provavelmente", "os registros indicam", "tudo indica que" | "most likely", "the records point to" |
| tradition (tradição) | "segundo a família", "conta-se na família", "na cidade se conta" | "the family says", "local memory has it" |
| speculative (especulação) | "talvez", "pode ter sido", "quem sabe" | "perhaps", "it may have been" |

Uma tradição ainda pode ser um ponto alto. Conte-a como tradição e depois acrescente o contexto documentado: "Segundo a família, vieram com um baú de madeira. Milhares fizeram a mesma viagem: só em 1891, São Paulo recebeu…" (com o número da fonte).

Rotas pontilhadas no mapa significam "rota representativa"; o cabeçalho mostra a legenda automaticamente.

## 5. Elementos na tela

- `years` (grande) e `title` (curto, 2 a 5 palavras) no cabeçalho.
- `part`: a etiqueta da linhagem ("Lado paterno · Vêneto"); `b` escolhe a cor. Use `"all"` para cenas de todos.
- `facts`: 3 a 6 etiquetas por cena: `#Título`, fatos da família ("Giovanni · n. 1866, Feltre") e 1 ou 2 pílulas do mundo (`W|13 de maio de 1888 · Lei Áurea`). Os fatos aparecem um a um durante a narração.
- `routes`: desenham a viagem durante a cena (`[id, 0.15, 0.85]`), com ícone de navio nos trechos por mar.
- `zone`: uma área ou linha destacada quando uma fronteira, um rio ou uma região importa (o polígono das secas, a zona cafeeira).
- `focus`: os lugares de que a cena trata (pulsam).
- Enquadramento: o cabeçalho cobre o canto superior esquerdo, os fatos o terço superior direito e o cartão de foto os 40% da esquerda. Escolha `cam` para os lugares da cena caírem no meio e na parte de baixo, e nas cenas com foto na metade direita (estenda `cam` para oeste); em cenas largas no sentido leste-oeste, estenda `cam` um pouco além dos lugares extremos. O `npm run check` avisa quando um lugar em foco fica coberto.
- Uma rota que termina numa cidade à esquerda da tela e uma foto não combinam na mesma cena: divida (a viagem sem foto, depois uma cena aproximada no destino com a foto).

## 6. Imagens

- Busque uma imagem em pelo menos metade das cenas: o lugar na época (cartão-postal, fotografia, gravura), o navio, o evento, um tipo de documento, um mapa de época.
- Só licenças livres (domínio público, CC0, CC BY, CC BY-SA), com autor e licença no cartão e nos créditos. Confira se a imagem mostra mesmo o lugar (homônimos são comuns) e a época.
- Marque a imagem na frase que ela ilustra: `[índiceDaFrase, chave, legenda, quantasFrases]`. Legendas: o quê e quando, abaixo de ~60 caracteres.
- Nada de imagens de familiares reais, a menos que o usuário as forneça e peça.

## 7. Duração

Umas 3 ou 4 frases por par pessoa-geração dá: ~25 pessoas → ~85 frases → ~11 minutos. Para uma versão curta (redes sociais, 2 a 3 minutos), deixe uma cena por migração e corte o detalhe das raízes.

## 8. Notas para a narração em pt-BR (Piper)

- O Piper lê números e anos escritos em algarismos ("em 1891", "25 dias"); escreva-os assim.
- Evite abreviações que soam estranhas lidas literalmente: escreva "aproximadamente", "São Paulo" (não "SP"), "século 19" ou "século dezenove" (não "séc. XIX"; algarismos romanos nem sempre são lidos direito).
- Nomes estrangeiros: mantenha a grafia original e teste. Se o `conferir_voz.py` apontar um nome mal pronunciado, troque por uma grafia fonética só no `say` (por exemplo "Djovâni" para Giovanni) e mantenha a grafia original nos fatos e legendas.
- Vozes: `faber` (padrão), `cadu` e `jeff` (qualidade "medium") e `edresson` (qualidade "low"). Ofereça ao usuário uma amostra curta de duas vozes se ele se importar. A velocidade padrão é 1,08 (um pouco mais lenta que o normal); `--speed 1.15` deixa mais pausado.
- Sem Piper, as vozes do Windows funcionam (`--engine windows`, "Microsoft Maria Desktop"), e no macOS a voz "Luciana" (`--engine say`). São mais robóticas.
- Depois da síntese, `conferir_voz.py` aponta frases em que uma palavra foi engolida; reescreva a frase ou mude a velocidade e gere de novo só ela (`--only`).

## 9. Revisão com o usuário

Antes da síntese, mostre ao usuário o roteiro das cenas (anos, título, uma linha cada) e as afirmações marcadas como tradição ou especulação que a história usa. Mudar o texto depois da síntese é barato por frase, mas refazer os tempos é mais fácil antes. Depois da renderização, ofereça primeiro o arquivo 720p (leve o bastante para celular), depois o master em 1080p.
