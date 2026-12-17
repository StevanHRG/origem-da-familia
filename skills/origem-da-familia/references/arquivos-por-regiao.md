# Arquivos e literatura por região

Conteúdo: Em qualquer lugar · Brasil, fontes nacionais · Registros paroquiais e civis · Brasil, por estado · Imigração · Escravidão · Ancestralidade indígena · Países de origem · Migração interna · Buscas por nome

*(sem API)*: leia com WebFetch ou o navegador embutido. *(abra no navegador)*: o site bloqueia robôs; mande o link ao usuário. `scripts/pesquisa/arquivos.py --links` imprime links de busca dos principais. Leis, datas e leitura de registros: [marcos-historicos-brasil.md](marcos-historicos-brasil.md). Endereços conferidos em dez/2026; se um falhar, procure o nome da instituição.

## Em qualquer lugar

- **Wikipedia** (pt, depois a língua da origem): orientação; siga as notas.
- **OpenAlex / Crossref / BDTD**: `artigos.py` (a BDTD traz as teses e dissertações brasileiras). Artigos da SciELO Brasil têm DOI `10.1590` (Crossref: `filter=prefix:10.1590`).
- **Internet Archive** (`arquivos.py --only ia`): almanaques, relatórios, viajantes, mapas. Tente grafias antigas: "Brazil", "Parahyba", "Coritiba", "Desterro" (Florianópolis até 1894).
- **Europeana** (`arquivos.py --only europeana`): fotos e mapas europeus (portos de emigração, regiões de origem).
- **HathiTrust** (https://www.hathitrust.org) e **Google Books** (https://books.google.com), *sem API; abra no navegador*: texto integral e trechos que confirmam fato e página.
- **Wikimedia Commons** (`commons_buscar.py`): imagens livres para o vídeo.

## Brasil, fontes nacionais

- **Hemeroteca Digital Brasileira** (Biblioteca Nacional, https://memoria.bn.gov.br/hdb/periodico.aspx, *sem API*): jornais do séc. XIX ao XX, inclusive do interior. Escolha Periódico, Período ou Local e busque uma palavra (lugar, fazenda, colônia, navio). OCR falho: tente variações. É formulário, sem link de busca direto.
- **BNDigital** (https://bndigital.bn.gov.br, *sem API*): manuscritos, mapas, iconografia. E **Brasiliana Fotográfica** (https://brasilianafotografica.bn.gov.br), **Projeto Resgate** (https://www.gov.br/bn/pt-br/central-de-conteudos/projeto-resgate, documentos coloniais do Arquivo Histórico Ultramarino por capitania), **Biblioteca Digital Luso-Brasileira** (https://bdlb.bn.gov.br/acervo, *abra no navegador*).
- **Arquivo Nacional**: **SIAN** (https://sian.an.gov.br, *abra no navegador*; cadastro gratuito ou gov.br), busca por lugar ou assunto, filtro "Arquivo Digital". **Outras bases** (https://www.gov.br/arquivonacional/pt-br/servicos/bases-de-dados/bases): Entrada de Estrangeiros (porto do Rio, 1875-1910; em manutenção em dez/2026), Movimentação de Portugueses (1808-1842), Acervo Judiciário (inventários, escravos, terras).
- **IBGE Biblioteca** (https://biblioteca.ibge.gov.br, *sem API*; marque "apenas itens digitalizados"): censos de 1872 (por paróquia, livres e escravos), 1890, 1900, 1920, 1940…; não houve censo em 1880, 1910 nem 1930. Censos dão números, não nomes: os manuscritos de 1872 a 1940 aparentemente não sobreviveram (Slenes, 1983). E a **Enciclopédia dos Municípios Brasileiros** (anos 1950-60): história e fotos de cada município.
- **IBGE Cidades** (ex.: https://cidades.ibge.gov.br/brasil/sp/ribeirao-preto/historico): "Histórico" e "Formação administrativa" (de que município o lugar se desmembrou, com leis e datas); o mesmo texto vem da API `servicodados.ibge.gov.br/api/v1/biblioteca?codmun=` (script `ibge.py`).
- **BDTD** (https://bdtd.ibict.br/vufind/, API JSON): teses e dissertações sobre quase todo município. Busque "lugar + tema + período".
- **SciELO** (https://www.scielo.br): a busca bloqueia scripts; use `artigos.py`.
- **Brasiliana Guita e José Mindlin, USP** (https://digital.bbm.usp.br, *sem API*): livros raros, viajantes, mapas.
- **Relatórios dos presidentes de província, 1830-1930** (CRL, https://ddsnext.crl.edu/brazil, *abra no navegador*): colônias, imigração, epidemias, ano a ano.
- **Legislação**: Planalto (https://www.planalto.gov.br/ccivil_03/), Câmara (https://www.camara.leg.br/legislacao), Senado (https://legis.senado.leg.br/norma/).
- **Achar o arquivo de um município**: cadastro do CONARQ por estado (https://www.gov.br/conarq/pt-br/servicos-1/consulta-as-entidades-custodiadoras-de-acervos-arquivisticos-cadastradas): arquivos municipais, de cúrias, de tribunais.

## Registros paroquiais e civis

Leis, datas e como ler: [marcos-historicos-brasil.md](marcos-historicos-brasil.md).

- **Paroquiais**: batismo, casamento e óbito ficam na paróquia ou, se antigos, no arquivo da cúria. Escreva à diocese atual do lugar; ela pode ter mudado.
- **Civis**: cartórios de Registro Civil (nascimento, casamento, óbito) e de notas (escrituras, testamentos). Cartórios de um município: Justiça Aberta do CNJ (https://justicaaberta.cnj.jus.br). Pedir certidão é busca por nome.
- **Catálogo do FamilySearch por lugar** (https://www.familysearch.org/search/catalog, *abra no navegador*; conta gratuita para imagens): Lugar "Brasil, São Paulo, Ribeirão Preto" lista livros de paróquias e cartórios digitalizados. Muitos são só imagens, sem índice: folheie pelo período. Folhear por lugar dispensa consentimento; buscar por nome, não.
- **Coleções por estado** (índice por nome e imagens por localidade), ex. Brazil, São Paulo, Catholic Church Records, 1640-2013 (https://www.familysearch.org/search/collection/2177299) e registro civil do Rio de Janeiro (…/1582573), RS (…/3741255), PR (…/2016194). Guia: https://www.familysearch.org/en/wiki/Brazil_Genealogy (*abra no navegador*).

## Brasil, por estado

- **SP**: **APESP** (https://www.arquivoestado.sp.gov.br, *abra no navegador*): acervo em parte digitalizado; originais da Hospedaria; fichas de estrangeiros, 1902-1980 (no FamilySearch); **Maços de População** (listas nominativas por freguesia, c. 1765-1836), o mais perto de um censo com nomes.
- **RJ**: **APERJ** (https://www.aperj.rj.gov.br); **Arquivo Geral da Cidade** (https://www.rio.rj.gov.br/web/arquivogeral), fotos de Augusto Malta. A Corte está no Arquivo Nacional.
- **MG**: **Arquivo Público Mineiro, SIAAPM** (https://www.siaapm.cultura.mg.gov.br): colonial e provincial, fotos, mapas.
- **BA**: **APEB** (Fundação Pedro Calmon, https://www.ba.gov.br/fpc/): sesmarias, Revolta dos Malês (1835), passaportes.
- **PE**: **APEJE** (Recife; sem site próprio confirmado, situação contestada em 2023). Diario de Pernambuco na Hemeroteca.
- **CE**: **Arquivo Público** (Fortaleza, Secult-CE https://www.ce.gov.br/secult/, com agendamento). Secas de 1877-79, 1915, 1932.
- **PR**: **Arquivo Público do Paraná** (https://www.parana.pr.gov.br/servicos/Servicos/Pesquisa/Pesquisar-documentos-no-Arquivo-Publico-do-Parana-qzoOXMN1): mais de 150 mil registros de imigrantes digitalizados, certidões gratuitas. Colônias polonesas, ucranianas (Prudentópolis), alemãs, italianas.
- **RS**: **APERS** (https://www.apers.rs.gov.br): processos, inventários, livros de notas; guia de fontes açorianas. **AHRS** (https://cultura.rs.gov.br/arquivo-historico-do-rio-grande-do-sul): colonização alemã (São Leopoldo, 1824) e italiana (Serra, 1875); atendimento agendado.
- **SC**: **Arquivo Público do Estado** (contatos no CONARQ). Colônias de Blumenau (1850) e Dona Francisca/Joinville (1851): Arquivo Histórico José Ferreira da Silva e Arquivo Histórico de Joinville.
- **ES**: **APEES** (https://ape.es.gov.br) e **Projeto Imigrantes** (https://imigrantes.es.gov.br): chegadas desde 1812. Busca por nome.
- **Amazônia**: **Centro de Memória da Amazônia, UFPA** (https://cma.ufpa.br): processos e inventários do Judiciário paraense, séc. XVIII-1970, com catálogos em PDF.
- **DF e Centro-Oeste**: **Arquivo Público do DF** (https://www.casacivil.df.gov.br/arquivo-publico/): Fundo Novacap, construção de Brasília. Goiás e Mato Grosso: CONARQ.

## Imigração para o Brasil

- **Museu da Imigração de SP** (antigo Memorial do Imigrante, https://museudaimigracao.org.br). **Acervo Digital** (https://acervodigital.museudaimigracao.org.br, *abra no navegador*): matrículas das Hospedarias do Bom Retiro (1882-87) e do Brás (1887-1958), listas de bordo de Santos (1888-1973); 1959-78 só no local. Achar uma pessoa ali é busca por nome.
- **Arquivo Nacional**: passageiros do porto do Rio (Entrada de Estrangeiros, 1875-1910); no FamilySearch, Brazil, Rio de Janeiro, Immigration Cards, 1900-1980.
- **Japoneses** (Kasato Maru, 1908): **Museu Histórico da Imigração Japonesa** (https://bunkyo.org.br/br/museu-historico/); NDL, **Cem anos de imigração japonesa no Brasil** (https://www.ndl.go.jp/brasil/pt/); **JICA Migration Museum** (https://www.jica.go.jp/domestic/jomm/).
- **Sírios e libaneses**: com passaporte otomano, aparecem como "turcos". Khayrallah Center (https://lebanesestudies.ncsu.edu); Oswaldo Truzzi, *Patrícios* (1997).
- **Judeus**: **Museu Judaico de São Paulo** (https://museujudaicosp.org.br), herdeiro do Arquivo Histórico Judaico Brasileiro.
- **Alemães**: **Instituto Martius-Staden** (https://www.martiusstaden.org.br); colônias do Sul: RS e SC.
- **Poloneses e ucranianos**: Paraná; vinham da Polônia russa e da Galícia austríaca.

## Escravidão e ancestralidade africana

- **SlaveVoyages** (https://www.slavevoyages.org/voyage/database): viagens por porto de embarque, de desembarque e ano. Diz de onde vinham os navios que chegavam a um porto numa época; não liga uma pessoa a um navio.
- **Paroquiais**: batismos, casamentos e óbitos de escravizados, com o senhor e às vezes a "nação" (mina, angola, benguela). **Slave Societies Digital Archive** (https://www.slavesocieties.org): livros paroquiais brasileiros digitalizados.
- **Inventários, testamentos, livros de notas**: inventários listam escravizados com nome, idade, origem e valor; os livros de notas registram vendas e **cartas de alforria**. Arquivos estaduais, Acervo Judiciário do Arquivo Nacional, cartórios. Cópias de listas da matrícula de escravos sobreviveram em parte em cartórios e arquivos locais (Slenes usou-as para Campinas).
- **Censo de 1872**: livres e escravos por paróquia, sem nomes.
- **A queima de 1890**: a decisão de Rui Barbosa, ministro da Fazenda, de 14/12/1890 mandou recolher das Tesourarias e queimar os "papéis, livros e documentos existentes nas repartições do Ministério da Fazenda, relativos ao elemento servil, matrícula dos escravos, dos ingênuos, filhos livres de mulher escrava e libertos sexagenários". A circular nº 29, de 13/05/1891 (ministro Alencar Araripe), mandou incinerar os livros e declarações da taxa de escravos. O alvo eram papéis fiscais que embasariam indenizações a ex-senhores. A ordem valia para a Fazenda: não alcançava registros paroquiais, inventários, testamentos, livros de notas, processos, atas de câmaras nem correspondência oficial. Houve queimas no Rio (1891-92) e em Salvador (1893), esta por ordem do governo estadual, com papéis da Alfândega, do Tesouro do Estado e da Secretaria do Governo; a extensão total nunca foi medida. Fontes: Lacombe, Silva e Barbosa, *Rui Barbosa e a queima dos arquivos* (Casa de Rui Barbosa, 1988, https://www.gov.br/casaruibarbosa/pt-br/centrais-de-conteudo/publicacoes/pdfs/rui-barbosa-e-a-queima-dos-arquivos-ocr.pdf); Slenes, "O que Rui Barbosa não queimou", *Estudos Econômicos* 13(1), 1983.

## Ancestralidade indígena

- Seja honesto: a "avó indígena" da tradição oral raramente aparece com etnia num documento. Os registros dizem "índio/índia", "gentio da terra", "carijó", "administrado" (SP colonial), "caboclo", ou nada (John M. Monteiro, *Negros da terra*, 1994).
- **Paroquiais** de "índios" e de aldeamentos: folheie pelo lugar. **Aldeamentos e diretorias de índios**: papéis provinciais nos arquivos estaduais e no SIAN.
- **FUNAI** (https://www.gov.br/funai/pt-br), consulta por pedido. **Museu do Índio** (https://www.gov.br/museudoindio/pt-br/assuntos/acervos/arquivistico): Fundo SPI (1910-1967), consulta remota.
- **Biblioteca Digital Curt Nimuendajú** (https://www.etnolinguistica.org), **Povos Indígenas no Brasil** (https://pib.socioambiental.org), Mapa Etno-histórico de Nimuendajú (IBGE/IPHAN, 2017): quem vivia onde.

## Países de origem

- **Portugal**: **DigitArq** (https://digitarq.arquivos.pt, *sem API*): Torre do Tombo e arquivos distritais; registros paroquiais por concelho e freguesia (cobertura desigual) e **passaportes** dos Governos Civis (destino "Brasil"). Braga: https://pesquisa.adb.uminho.pt. Açores e Madeira: arquivos regionais.
- **Itália**: **Portale Antenati** (https://antenati.cultura.gov.it, *abra no navegador*): registros civis (desde 1866 em toda a Itália, antes em várias regiões) por comune, ano e tipo, grátis. Antes, paróquia ou diocese. Archivi di Stato: originais e listas de leva. Gênova: **MEI** (https://www.museomei.it), **CISEI** (https://www.ciseionline.it, por nome).
- **Espanha**: **PARES** (https://pares.cultura.gob.es, *abra no navegador*) e seu Portal de Movimientos Migratorios Iberoamericanos. Galícia: **Arquivo da Emigración Galega** (https://consellodacultura.gal/arquivo-da-emigracion-galega).
- **Alemanha**: listas de passageiros de Hamburgo, 1850-1934 (Staatsarchiv Hamburg; imagens no Ancestry, filmes no FamilySearch); as de Bremen quase todas se perderam. **Matricula** (https://data.matricula-online.eu): livros paroquiais por paróquia. **Deutsche Digitale Bibliothek** (https://www.deutsche-digitale-bibliothek.de).
- **Japão**: koseki só para parentes; para a província de origem, JICA e NDL.
- **Líbano e Síria**: livros paroquiais (maronitas, ortodoxos, melquitas) nas aldeias de origem.
- **Polônia e Ucrânia**: https://www.szukajwarchiwach.gov.pl (*abra no navegador*), por localidade; Galícia: arquivos de Lviv.
- **Países Baixos**: Carambeí (1911), Holambra (1948); Open Archieven (https://www.openarchieven.nl, por nome).

## Migração interna

- **Nordeste → Sudeste**: a Hospedaria do Brás recebeu muitos brasileiros, sobretudo nordestinos a partir dos anos 1930 ("cearenses" já em 1888); registros no Acervo Digital até 1958.
- **Borracha** (c. 1870-1912) e **soldados da borracha** (1943-45, SEMTA): do Ceará para Amazonas, Pará e Acre. SEMTA no Arquivo Nacional (também na regional do DF); depoimentos no Senado; teses na BDTD.
- **Brasília** (1956-60): candangos de Goiás, Minas e Nordeste; Fundo Novacap no Arquivo Público do DF.
- **Fronteiras agrícolas**: norte do Paraná (café, 1930-60), oeste paulista, Rondônia (1970). BDTD: "migração + destino + década"; Hemeroteca: jornais locais.

## Buscas por nome

FamilySearch (índices e árvore), Ancestry (https://www.ancestry.com, *abra no navegador*), MyHeritage (https://www.myheritage.com.br), Geni, os índices do Museu da Imigração e dos imigrantes do PR e do ES, CISEI, Movimientos Migratorios, Deutsche Auswanderer-Datenbank, Geneteka, Open Archieven, fichas de imigração, cemitérios (Find a Grave, BillionGraves) e certidões, inclusive de **inteiro teor**, pelo Registro Civil (https://registrocivil.org.br) ou no cartório: tudo isso se busca pelo nome da pessoa. Pode achar um antepassado, mas envia sobrenomes da família a um serviço de fora. Faça só quando o usuário pedir e concordar que os nomes sejam enviados, uma busca de cada vez. Sem isso, fique em lugar e período. O usuário sempre pode fazer essas buscas ele mesmo e trazer o resultado.
