# Roteiro de pesquisa: cada lugar na sua época

Conteúdo: 1. Regras básicas · 2. O ciclo de um lugar · 3. As dez perguntas · 4. Ordem de busca e ferramentas · 5. Como escrever as buscas · 6. Como avaliar as fontes · 7. Raciocinar a partir dos registros · 8. A espinha dos eventos do mundo · 9. Dividir o trabalho entre subagentes · 10. Quando está pronto

O objetivo não é um resumo de Wikipedia sobre cada cidade. É responder: *como era este lugar nos anos em que esta pessoa nasceu ali, por que a família estava lá e o que a empurrou ou atraiu para outro lugar?* Cada frase que chega à história precisa vir de uma fonte, e o grau de certeza precisa chegar intacto até a narração.

## 1. Regras básicas

- **Pesquise lugares e épocas, nunca pessoas.** Buscas na web, APIs e páginas abertas levam só nomes de lugares, anos, eventos e temas. O nome de alguém da família nunca entra numa busca, URL ou formulário. Nomes ficam nos arquivos locais. Os scripts de `scripts/pesquisa/` foram feitos com essa regra. Sobrenomes também são nomes: "origem do sobrenome X" só com autorização explícita do usuário (veja o fim de `arquivos-por-regiao.md`).
- **Uma afirmação, uma fonte, um grau de confiança.** Escreva cada achado como uma afirmação em `pesquisa/dossie.json`, com a fonte e o grau `documented / probable / tradition / speculative` (documentado / provável / tradição / especulação). Sem fonte, é `speculative`, e a história diz isso.
- **Fonte primária vale mais que secundária, que vale mais que terciária.** Um registro paroquial, um censo (1872, 1890, 1920, 1940), um relatório de presidente de província, um almanaque ou um jornal da época valem mais que um artigo; um artigo ou tese vale mais que a Wikipedia; a Wikipedia vale mais que o site da prefeitura. A Wikipedia serve para se orientar e pelas referências dela: siga as referências.
- **Leia as fontes na língua do lugar.** O melhor material sobre uma vila do Vêneto está em italiano; sobre uma freguesia do Minho, em português de Portugal; sobre uma aldeia da Galícia, em espanhol ou galego; sobre uma colônia alemã no Sul, muitas vezes em alemão; sobre uma província japonesa, em japonês. Leia e traduza mentalmente. Cite trechos curtos; não reproduza passagens longas.
- **Guarde os becos sem saída.** Uma pergunta sem resposta vai para `open_questions`, com o arquivo que provavelmente tem a resposta. Isso é útil para a família e honesto no relatório.

## 2. O ciclo de um lugar

Rode primeiro `python -I scripts/arvore.py alvos arvore.json pesquisa/alvos.json`. Cada alvo é um lugar (como está escrito) com os anos em que a família esteve lá (`window`) e o papel dele (nascimento, batismo, residência, chegada, falecimento, registro). Depois, para cada alvo:

1. **Identifique o lugar.** `python -I scripts/pesquisa/lugares.py "<lugar como está escrito>" [--near lon,lat]`. Escolha o candidato que combina com o contexto (o distrito certo no estado certo, não um homônimo: existem dezenas de "Santa Cruz" e "São José"). Anote o QID, as coordenadas, os nomes em outras línguas e a cadeia administrativa. Se nada bate, o lugar provavelmente mudou de nome, foi desmembrado ou era um distrito ou freguesia de outro município; veja o §7 e `marcos-historicos-brasil.md`, Parte 2. Para lugares no Brasil, rode também `python -I scripts/pesquisa/ibge.py "<município ou distrito>" [--uf XX]`: a formação administrativa mostra de que município ele era distrito em cada época e os nomes antigos dos distritos.
2. **Fixe a época.** A janela de `alvos.json`, alargada em uma geração antes do nascimento mais antigo lá. É quando a família chegou ou já estava enraizada.
3. **Responda às dez perguntas** (§3), na ordem de busca do §4.
4. **Escreva as afirmações** em `dossie.json` durante a pesquisa, não no fim: `place`, `when`, `topic`, `text`, `confidence`, `sources`, `people` (ids, só local).
5. **Junte imagens**: uma foto, mapa ou gravura de época do lugar, do navio, do evento (`commons_buscar.py`). Anote a licença.
6. **Anote as perguntas em aberto.**

Siga os lugares na ordem em que a família viveu neles: as migrações aparecem cedo.

## 3. As dez perguntas

Para cada lugar × época, tente responder à maioria. São elas que transformam uma lista de locais de nascimento numa história:

1. **Nome e situação.** Como o lugar se chamava, em que línguas, e a que unidade pertencia? No Brasil: freguesia ou paróquia, vila, termo, comarca, província (até 1889) ou estado; se era distrito de outro município, quando se emancipou. Na Europa: comune e província italiana, freguesia e concelho portugueses, municipio e província espanhóis, a região alemã ou austríaca. Quando isso mudou e como?
2. **Quem vivia lá.** Tamanho e composição da população na época: livres e escravizados, indígenas, imigrantes de cada origem, católicos e outras religiões, população rural e urbana. Use os censos (1872, 1890, 1900, 1920, 1940), relatórios de província e almanaques.
3. **Do que as pessoas viviam.** A economia local: café, cana, algodão, borracha, gado, mate, mineração, pesca, comércio, ferrovia, indústria. Isso diz o que um ancestral provavelmente fazia.
4. **Guerras e violência** no tempo de vida da pessoa: Guerra do Paraguai e o recrutamento, Canudos, Contestado, revoltas regionais, cangaço, 1930 e 1932, as Guerras Mundiais nos países de origem.
5. **Migrações.** Gente chegou (imigração subsidiada para as fazendas de café, colônias no Sul, retirantes da seca, migrantes nordestinos em São Paulo) ou saiu (seca, ciclo da borracha, êxodo rural, construção de Brasília)? Quem organizou, por terra ou por mar, por qual rota?
6. **O outro lado do espelho.** Quando a família chegou a um lugar, quem estava lá antes, e quem foi deslocado? A imigração subsidiada para o café foi pensada para substituir o trabalho escravizado às vésperas e depois da Abolição; colônias no Sul ocuparam terras indígenas; uma família que saiu do Vêneto deixou para trás uma crise agrária. No país de origem: por que se emigrava daquela aldeia naqueles anos? Costuma ser a parte mais forte da história, e é bem documentada.
7. **Desastres e doenças**: secas, enchentes, febre amarela, varíola, gripe espanhola de 1918, geadas que arrasaram cafezais.
8. **Leis e instituições** que tocaram a família: registro civil obrigatório (1889), casamento civil (1890), Abolição (1888), Grande Naturalização (1889), cotas de imigração (1934), campanha de nacionalização do Estado Novo (proibição de línguas estrangeiras em escolas e jornais), restrições a italianos, alemães e japoneses a partir de 1942. As datas e as fontes estão em `marcos-historicos-brasil.md`.
9. **O que ainda existe**: a igreja matriz onde foram batizados, o cemitério, a estação de trem, a fazenda, a hospedaria (hoje Museu da Imigração), o museu local, um açude, uma festa, um prato, um sotaque.
10. **O que o registro sugere.** Local do registro civil ou do batismo, padrinhos, idade declarada, sobrenome, "natural de", registro tardio. Veja o §7.

## 4. Ordem de busca e ferramentas

| passo | o quê | como |
|---|---|---|
| 1 | Orientação | Wikipedia na língua local e em português/inglês (links do `lugares.py`). Leia com WebFetch. Colete as referências. Para municípios brasileiros, `scripts/pesquisa/ibge.py` traz o Histórico e a formação administrativa do IBGE: de qual município cada um se desmembrou e quando. |
| 2 | Produção acadêmica | `scripts/pesquisa/artigos.py` (OpenAlex + Crossref + BDTD; cobre boa parte da SciELO e as teses e dissertações brasileiras). Rode várias formulações em várias línguas. Abra os PDFs que importam (`oa_url`) e leia as páginas relevantes; cite as páginas. A história local brasileira está muito em dissertações de mestrado: abra o PDF no repositório da universidade (link da BDTD). |
| 3 | Fontes primárias digitalizadas | `scripts/pesquisa/arquivos.py` (Internet Archive, Europeana) e `--links` para os acervos sem API: Hemeroteca Digital, BNDigital, Arquivo Nacional, IBGE (censos e a Enciclopédia dos Municípios), FamilySearch (catálogo por lugar), Antenati, DigitArq, PARES. |
| 4 | Estatísticas | Tabelas de censo e almanaques por município: veja `arquivos-por-regiao.md`. Um só número ("em 1872 a paróquia tinha 9.400 livres e 2.100 escravizados") ancora uma cena. |
| 5 | Imprensa | Jornais da época na Hemeroteca Digital (busca por palavra dentro de cada jornal e período) e imprensa dos países de origem. |
| 6 | Imagens | `scripts/pesquisa/commons_buscar.py`, depois Brasiliana Fotográfica, acervos de museus, Europeana. Só use imagens com licença livre clara; anote autor e licença. |
| 7 | Local e oral | Sites de prefeituras, câmaras e associações (de descendentes, de imigrantes), histórias locais, blogs. Boas pistas, mas em geral `tradition` até serem confirmadas. |

Use o WebSearch (modo `extended` para temas de nicho ou em outras línguas) para achar o que as APIs não cobrem, e depois abra as páginas com WebFetch. Quando um site recusar acesso automatizado, use o navegador embutido se o usuário estiver acompanhando, ou siga em frente. Nunca tente contornar um bloqueio.

Quando baixar um PDF, leia-o localmente (`uv run --with pypdf python -I -c "…"`) e cite a página.

## 5. Como escrever as buscas

Uma busca tem uma **forma do lugar**, um **marcador de época** e um **tema**. Varie os três.

- **Formas do lugar**: o nome atual, o nome antigo (Desterro para Florianópolis, Vila Rica para Ouro Preto), o município de que era distrito, a freguesia ou paróquia, a região (Mogiana, Alta Paulista, Sertão Central, Vale do Itajaí, Serra Gaúcha), a grafia antiga (com "y", "ph", "th", "ll": "Villa", "Parahyba", "Nictheroy") e os nomes em outras línguas que o `lugares.py` devolve (`names`, `aliases`, `official_names`).
- **Marcadores de época**: um ano ou década, uma guerra ("Guerra do Paraguai"), uma lei ("Lei Áurea", "Grande Naturalização"), um ciclo econômico ("ciclo do café", "ciclo da borracha"), um regime ("Império", "Primeira República", "Estado Novo").
- **Temas na língua local**: migração (imigração, colonos, retirantes, migrantes / emigrazione, emigranti / emigración / Auswanderung / 移民), população (recenseamento, censo, população / censimento / padrón), economia (café, fazenda, colonato / caffè / café), povoamento (colônia, núcleo colonial, aldeamento), registros (registro paroquial, livro de batismos / registri parrocchiali / registos paroquiais / Kirchenbuch).

Exemplos (só lugares e épocas):
- `"Ribeirão Preto imigração italiana 1890"`, `"Feltre emigrazione Brasile 1891"`, `"provincia di Belluno emigrazione 1880-1900"`
- `"Quixadá seca 1915"`, `"Ceará retirantes 1932 campos de concentração"`
- `"Hospedaria de Imigrantes do Brás migrantes nordestinos 1950"`
- `"Góis concelho emigração Brasil século XIX"`, `"Minho emigração Brasil passaportes 1900"`

Faça de 5 a 15 buscas para cada lugar importante; menos para os lugares de passagem.

## 6. Como avaliar as fontes

| nota | exemplos | confiança que pode sustentar |
|---|---|---|
| A | documento de arquivo com notação; registro paroquial ou civil; tabela de censo; texto de lei; artigo revisado por pares ou tese que cita arquivos | `documented` |
| B | livro acadêmico sem detalhe de arquivo; obra de referência; texto de museu; jornal sério da época | `documented` se duas concordarem; senão `probable` |
| C | Wikipedia; página de história da prefeitura; site de associação ou fundação | `probable` no máximo; siga as fontes dela |
| D | blog, fórum, grupo de Facebook da cidade, memória da família | `tradition` |

Confira todo número e data precisos com uma segunda fonte quando forem centrais numa cena. Quando as fontes discordarem, mantenha as duas e diga isso.

## 7. Raciocinar a partir dos registros

Os registros brasileiros escondem muita história. A Parte 2 de `marcos-historicos-brasil.md` detalha os padrões; os mais úteis:

- **Antes de 1889, o batismo é a certidão.** O registro civil só se tornou obrigatório em 1889; antes disso, a data e o local que importam são os do batismo, na paróquia. Padrinhos são pistas de rede social e de origem. "Exposto" é criança abandonada; "filho natural" é filho fora do casamento.
- **"Natural de" é o lugar de origem.** Em registros de casamento e óbito, "natural de Feltre, Reino da Itália" ou "natural da freguesia de…" aponta o lugar a pesquisar no país de origem.
- **Registros tardios e idades arredondadas.** Muita gente foi registrada anos depois de nascer, com idade estimada. Uma diferença improvável entre pais e filhos costuma ser artefato de registro, não fato.
- **Sobrenomes não eram fixos.** Irmãos podiam ter sobrenomes diferentes; mulheres mudavam ou não ao casar; sobrenomes devocionais (de Jesus, dos Santos, da Conceição, do Bonfim) não indicam parentesco; pessoas escravizadas aparecem só com o prenome e o nome do senhor. Um sobrenome igual ao de uma família famosa não prova descendência.
- **Nomes de imigrantes mudavam.** Prenomes eram aportuguesados e o escrivão escrevia o que ouvia: Wilhelm vira Guilherme, Giuseppe vira José, Giovanni vira João, Wojciech vira Alberto (exemplos e fonte em `marcos-historicos-brasil.md`, Parte 2). Teste cada leitura contra a época e as rotas de migração antes de concluir, e escreva o raciocínio como `probable` ou `speculative`.
- **Municípios e paróquias mudam.** Distritos viram municípios, paróquias são criadas e divididas, nomes mudam. O lugar escrito na certidão pode ser hoje outro município. Use o histórico do IBGE e a Enciclopédia dos Municípios Brasileiros.

## 8. A espinha dos eventos do mundo

A história alterna momentos da família com o que acontecia no país e no mundo. Monte em `dossie.world` uma lista de 10 a 20 eventos dentro dos anos da família, cada um com data, alcance (`world`, `country`, `region`) e fonte. Prefira eventos que tocaram os lugares da família (uma seca que atingiu o sertão deles, uma lei que mudou o registro ou a cidadania, uma crise que derrubou o preço do café) a manchetes genéricas. Confira as datas exatas: elas aparecem na tela. `marcos-historicos-brasil.md`, Parte 1, traz uma lista de leis e eventos brasileiros com datas e fontes conferidas para começar.

## 9. Dividir o trabalho entre subagentes

Com mais de uns seis lugares, entregue cada grupo de lugares próximos a um subagente, para a pesquisa correr em paralelo e o contexto principal ficar pequeno. Passe a cada um:

- os lugares (como estão escritos), as coordenadas ou QIDs se já souber e as janelas de anos (nenhum nome de pessoa);
- as dez perguntas, a ordem de busca e as dicas de busca deste arquivo (aponte o caminho deste arquivo e de `arquivos-por-regiao.md`);
- o formato de saída: afirmações, lugares e fontes no formato de dossiê de `formatos-de-dados.md`, mais perguntas em aberto e candidatas a imagem (títulos do Commons com licença);
- as regras: só lugares e épocas nas buscas, citar páginas, graduar a confiança, não contornar bloqueios.

Junte os resultados num único `dossie.json`, elimine fontes duplicadas e confira de novo as afirmações em que a história vai se apoiar.

## 10. Quando está pronto

- todo lugar-alvo foi identificado (ou explicado por que não dá);
- todo lugar da família tem pelo menos três afirmações, e toda migração tem seu porquê, quando e como;
- há de 10 a 20 eventos datados do mundo e do país na espinha;
- toda afirmação que a história vai usar tem fonte, e tudo o que for mais fraco que `documented` está dito assim na narração;
- há candidatas a imagem para a maioria das cenas;
- `gerar_relatorio.py` roda sem o aviso de "afirmações sem fonte".
