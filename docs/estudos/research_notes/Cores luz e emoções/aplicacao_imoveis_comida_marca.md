# Cor e luz aplicadas: fotos de anúncio (Airbnb/imóveis), fotos de comida e cardápio em apps de entrega, e identidade de marca

Notas de pesquisa. Data das buscas: 24/12/2026. Títulos das fontes no idioma original.

**Como ler estas notas**

- **Leitura:** cada fonte traz o quanto foi lido nesta sessão: `[integral]`, `[parcial]` (trechos do texto completo), `[resumo]` (só abstract, registro de biblioteca ou release) ou `[inacessível]` (não abriu; o que se diz dela vem de terceiros).
- **Confiança:** alta, média ou baixa, sempre com o motivo.
- **Tipo de evidência:** experimento (causal dentro do laboratório), quase-experimento com dados reais, correlação observacional, pesquisa de opinião, dado interno de empresa, ou folclore sem fonte primária.
- "Fonte comercial" indica possível conflito de interesse.
- Contas marcadas como "cálculo meu" não estão no texto original.

**Resumo geral em cinco linhas**

1. Foto de anúncio: há evidência forte de que foto melhor aumenta a ocupação. O que mais pesa é nitidez, luz uniforme e clara e figura bem separada do fundo. Tom quente e saturação ajudam menos.
2. Comida: a cor muda a expectativa de sabor. Saturação mais alta aumenta frescor percebido e intenção de compra em experimento. Cor estranha ao alimento derruba o apetite, seja azul ou vermelha.
3. "Azul tira a fome" e "vermelho e amarelo dão fome" não têm base experimental sólida. São convenção e associação aprendida.
4. Marca: as estatísticas "80% de reconhecimento" e "62–90% do julgamento em 90 segundos" não têm estudo primário localizável. O que a pesquisa sustenta é mais modesto: adequação da cor ao produto e associações médias entre matiz e personalidade.
5. Brasil: quase não há estudo brasileiro com dados próprios nas três áreas. O que existe de específico é regra de plataforma e direito do consumidor (iFood, Procon-SP, Idec, Conar).

---

## 1. Fotos de anúncio: o que os estudos de Airbnb e imóveis mostram sobre qualidade da foto e demanda

### Takeaway
Fotos profissionais ("verificadas") do Airbnb estão ligadas a ocupação 8,98% maior no artigo publicado (17,51% na versão preliminar), e o efeito some quando se controlam 12 atributos mensuráveis da imagem, ou seja, o ganho vem da foto em si e não do selo. Os atributos de maior peso são nitidez, iluminação uniforme, brilho e separação figura-fundo; tom quente, saturação e regra dos terços têm efeito positivo, porém menor.

### Cited Findings

**Estudo central (duas versões do mesmo estudo; não contar como duas confirmações)**

- **Versão publicada.** Zhang, Lee, Singh & Srinivasan, "What Makes a Good Image? Airbnb Demand Analytics Leveraging Interpretable Image Features", *Management Science* 68(8), 2022, pp. 5644–5666. `[resumo]` (texto completo pago; abstract lido via Semantic Scholar). Painel de 7.423 imóveis por 16 meses, diferenças-em-diferenças com aprendizado profundo: imóveis com fotos verificadas tiveram ocupação 8,98% maior do que os com fotos do anfitrião. Os autores medem 12 atributos em três grupos (composição, cor, figura-fundo) e relatam que "a maioria das correlações é significativa e na direção teorizada". Limite: o próprio abstract chama a relação atributo-demanda de correlação. Confiança: alta para o número de 8,98% (periódico de primeira linha, desenho quase-experimental); média para a causalidade de cada atributo. — [Semantic Scholar / DOI 10.1287/mnsc.2021.4175](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1287/mnsc.2021.4175?fields=title,abstract); [INFORMS](https://pubsonline.informs.org/doi/10.1287/mnsc.2021.4175)
- **Versão preliminar (working paper, c. 2017).** Mesmos autores, "How Much is an Image Worth? Airbnb Property Demand Analytics Leveraging A Scalable Image Classification Algorithm". `[parcial]` (PDF de 32 páginas; lidos resumo, dados, Tabelas 6–8, seção 4.6 e limitações). Painel de 7.711 imóveis em 7 cidades dos EUA, jan/2016 a abr/2017, mais de 510.000 fotos. Fotos verificadas: +3,687 pontos percentuais de dias ocupados sobre base de 21,057%, isto é, +17,51% de demanda e US$ 2.521 por ano. Trocar todas as fotos de baixa qualidade por fotos de alta qualidade feitas por outro profissional: +3,016 pontos e US$ 2.061,90 por ano num imóvel de US$ 187,30 a diária. 58,83% do efeito vem da qualidade da imagem. — [PDF hospedado por terceiro](https://higherbookings.com/wp-content/uploads/2018/09/How-Much-is-an-Image-Worth-Airbnb-Property-Demand-Analytics-Leveraging-A-Scalable-Image-Classification-Algorithm.pdf)
- **Diferença entre versões.** O efeito caiu de 17,51% (preliminar) para 8,98% (publicado). Usar 8,98% como número de referência; sites de marketing costumam citar o maior. — mesmas duas fontes acima.
- **Os 12 atributos (Tabela 6 do working paper).** Composição: dominância diagonal, equilíbrio visual de intensidade, equilíbrio visual de cor, regra dos terços. Cor: tom quente (parcela de cores quentes), saturação, brilho, contraste de brilho (iluminação desigual), clareza/nitidez. Figura-fundo: diferença de área, de cor e de textura entre figura e fundo. — [working paper](https://higherbookings.com/wp-content/uploads/2018/09/How-Much-is-an-Image-Worth-Airbnb-Property-Demand-Analytics-Leveraging-A-Scalable-Image-Classification-Algorithm.pdf)
- **Efeito de cada atributo na demanda (Tabela 8 do working paper; coeficiente = pontos percentuais de dias ocupados por 1 desvio-padrão de melhora; N = 122.707 observações; R² = 0,6027).** Entre parênteses, o ganho relativo sobre a base de 21,057% (cálculo meu, exceto tom quente e saturação, que o texto dá).

| Atributo | Coeficiente | Estatística t | Ganho relativo |
|---|---|---|---|
| Clareza/nitidez | +3,440 | 15,21 | ≈ 16,3% |
| Contraste de brilho (luz desigual) | −2,721 | −10,04 | ≈ −12,9% |
| Diferença de área figura-fundo | +2,624 | 10,22 | ≈ 12,5% |
| Diferença de cor figura-fundo | +2,201 | 9,97 | ≈ 10,5% |
| Brilho | +1,592 | 6,17 | ≈ 7,6% |
| Dominância diagonal | +1,245 | 7,05 | ≈ 5,9% |
| Saturação | +0,908 | 5,79 | 4,31% |
| Regra dos terços | +0,891 | 3,87 | ≈ 4,2% |
| Tom quente | +0,824 | 3,11 | 3,91% |
| Equilíbrio visual de cor | +0,729 | 2,69 | ≈ 3,5% |
| Equilíbrio visual de intensidade | +0,561 | 2,26 | ≈ 2,7% |
| Diferença de textura figura-fundo | +0,272 | 2,13 | ≈ 1,3% |

  Com os 12 atributos no modelo, o efeito de ter foto verificada cai para 0,351 e deixa de ser significativo (t = 1,41). O texto dá também: 1 desvio-padrão a menos de contraste de brilho = 9,93 dias a mais por ano; diferença de área = 9,58 dias; de cor = 8,03 dias; de textura = 0,99 dia. Limite: números da versão preliminar, podem ter mudado na publicada; atributos medidos como média de todas as fotos do anúncio; EUA, 2016–2017. Confiança: média. — [working paper, Tabela 8 e seção 4.6.2](https://higherbookings.com/wp-content/uploads/2018/09/How-Much-is-an-Image-Worth-Airbnb-Property-Demand-Analytics-Leveraging-A-Scalable-Image-Classification-Algorithm.pdf)
- **O que diferencia a foto profissional (Tabela 7 do working paper; médias de baixa qualidade / alta qualidade não verificada / verificada).** Brilho 136,0 / 154,2 / 175,8. Contraste de brilho 60,6 / 58,0 / 54,0 (menor é melhor). Clareza 0,324 / 0,413 / 0,595. Tom quente 0,738 / 0,751 / 0,789. Diferença de cor figura-fundo 23,1 / 33,1 / 39,1. Saturação 59,0 / 73,9 / 73,7: a foto profissional não é mais saturada que a boa foto amadora. Regra dos terços: sem diferença entre as duas de alta qualidade. — [working paper, Tabela 7](https://higherbookings.com/wp-content/uploads/2018/09/How-Much-is-an-Image-Worth-Airbnb-Property-Demand-Analytics-Leveraging-A-Scalable-Image-Classification-Algorithm.pdf)
- **Limites declarados pelos autores.** Classificador de qualidade com 90,4% de acerto (não perfeito) e ausência de dados do processo de busca: não separam o efeito da foto de capa na página de resultados. Quantidade de fotos também tem coeficiente positivo (0,0820 por foto, t = 9,10). — [working paper, seção 5](https://higherbookings.com/wp-content/uploads/2018/09/How-Much-is-an-Image-Worth-Airbnb-Property-Demand-Analytics-Leveraging-A-Scalable-Image-Classification-Algorithm.pdf)

**Confirmação independente (outros autores, outros dados)**

- He, Li & Wang, "Image features and demand in the sharing economy: A study of Airbnb", *International Journal of Research in Marketing* 40(4), 2023, pp. 760–780. `[resumo]` (via RePEc). Estuda a imagem de capa (a que aparece na busca) em Nova York e São Francisco, 16 noites de festas de fim de ano, com escore de propensão e variáveis instrumentais. Sala de estar na capa: taxa de reserva cerca de 35% maior, ≈ US$ 728 a mais no período. Mais elementos de design de interiores na capa: mais reservas. Quarto na capa: menos reservas. Nitidez, brilho e contraste têm efeito, porém menor que o do conteúdo. Limite: período curto e atípico, duas cidades dos EUA. Confiança: média. — [RePEc](https://ideas.repec.org/a/eee/ijrema/v40y2023i4p760-780.html)

**Fotos enganosas e decepção do hóspede**

- Zhang, Wei, Line & Cheng, "When positive reviews backfire: The effect of review dispersion and expectation disconfirmation on Airbnb guests' experiences", *International Journal of Hospitality Management* 96, 2021, 102979. `[resumo]` (via resumo da UCF). Experimentos com cenários: quando a realidade fica abaixo do que o anúncio prometeu, o hóspede percebe injustiça e reage mal; a descrição do imóvel é tratada como publicidade enganosa. Limite: trata de descrição e avaliações, não de foto editada. Confiança: média para o mecanismo, baixa para transposição direta a fotos. — [UCF Rosen Research Review](https://www.ucf.edu/hospitality-tourism/expectation-disconfirmation-the-hidden-menace-of-positive-airbnb-reviews/)
- Wang et al., *Annals of Tourism Research* 112, 2025. `[resumo]` (via resultado de busca). Quase-experimento: fotos postadas por hóspedes reduzem, em média, as vendas do imóvel, mais ainda quando são de baixa qualidade ou de interiores. Leitura possível: a foto do hóspede expõe a distância entre a foto do anúncio e o real. Confiança: baixa (não li o artigo). — [RePEc](https://ideas.repec.org/a/eee/anture/v112y2025ics0160738325000295.html)

**Orientação oficial da plataforma (fonte comercial, sem dados)**

- Airbnb, "Upgrade your listing photos", publicado em 20/06/2024, atualizado em 08/11/2024. `[integral via extração]`. Luz natural suave como fonte principal; flash desligado; cortinas abertas; luz artificial só se ainda ficar escuro; externas na hora dourada (60 min após o nascer e antes do pôr do sol); tirar objetos soltos; foto horizontal (a busca corta em quadrado); assunto centralizado com grade; câmera sem inclinar para cima ou para baixo, "para uma visão realista"; misturar planos abertos, médios e detalhes; ajustar brilho, contraste e realces; mínimo de 1200 × 800 pixels; mostrar ao hóspede o que ele vai encontrar. — [Airbnb Resource Center](https://www.airbnb.com/resources/hosting-homes/a/upgrade-your-listing-photos-46)
- Números como "fotos profissionais = 40% mais ganhos, 24% ou 28% mais reservas, 26% de diária maior" circulam em blogs atribuídos a "pesquisa do Airbnb"; os valores divergem entre sites e não localizei a fonte primária. Tratar como folclore até prova. Confiança: baixa. — [expertphotography.com](https://expertphotography.com/airbnb-photography); [minoan.com](https://minoan.com/blog/airbnb-photography)

### Inferences
- A ordem de prioridade que os dados sugerem para edição é: (1) nitidez; (2) luz uniforme, sem áreas estouradas nem cantos escuros; (3) clarear; (4) destacar o assunto do fundo por tamanho e cor; (5) composição; (6) aquecer e saturar com moderação. Aquecer e saturar são os ajustes de menor retorno medido.
- A regra dos terços aparece em blogs como "o atributo mais importante", mas isso vem de uma frase do working paper restrita ao grupo composição. Na Tabela 8 o coeficiente dela (0,891) é menor que o de sete outros atributos.
- A orientação do Airbnb de centralizar o assunto convive com o efeito positivo de regra dos terços e diagonais no estudo. Não há contradição necessária (são médias de todas as fotos do anúncio), mas nenhuma fonte testa as duas composições lado a lado.
- A direção aprovada no projeto (luz, sombra e ângulo sem alterar o imóvel) é compatível com a evidência: o ganho medido vem de atributos fotográficos, e as fontes sobre expectativa frustrada indicam custo quando a imagem promete o que o imóvel não entrega. Atenção a um ponto: "contraste de brilho" alto (luz dura, sombras fortes) foi o único atributo com efeito negativo, então sombra dramática deve ser usada com cautela.
- A capa com sala de estar e com mais elementos de decoração rendeu mais que capa com quarto em um estudo; vale testar a ordem das fotos, com a ressalva do período e das cidades.

### Gaps
- Tabelas de atributos da versão publicada na *Management Science* não foram lidas (acesso pago; SSRN e apêndice da CMU não abriram). Os coeficientes acima são do working paper.
- Não encontrei estudo que meça diretamente foto editada ou enganosa de anúncio contra nota, reclamação ou cancelamento.
- Não encontrei estudo sobre "bagunça/desordem" como variável isolada em fotos de Airbnb; só a recomendação oficial de retirar objetos.
- **Brasil:** nenhuma pesquisa brasileira sobre fotos de anúncio e demanda apareceu. Os estudos brasileiros sobre Airbnb tratam de mercado de aluguel e impacto econômico. Todos os números acima são dos EUA, 2016–2017 e 2023.

---

## 2. Cores e tons de ambiente associados a preço de venda ou preferência (Zillow e similares)

### Takeaway
As análises de cor de tinta da Zillow são pesquisas de opinião com imagens, não registros de venda: medem quanto compradores dizem que pagariam. Os "vencedores" mudam de ano para ano, o que aponta para moda e não para efeito estável. Fonte comercial e observacional; não usar como prova de causa.

### Cited Findings
- **Zillow, análise de 2023.** `[resumo]` (via CBS News, 20/06/2023; página da Zillow devolveu erro 403). Pesquisa com 4.700 compradores recentes e potenciais dos EUA, que viram imagens de casas com interiores e portas em 10 ou 11 cores e avaliaram percepção, intenção de visitar e quanto pagariam. Cozinha cinza-chumbo: cerca de US$ 2.512 a mais; sala ou quarto cinza-escuro: cerca de US$ 1.755; banheiro marrom terracota: cerca de US$ 1.624; cozinha branca: mais de US$ 600 a menos. Limite: preço declarado diante de imagem, não venda real; a matéria não explica como "casas semelhantes" foram pareadas. Confiança: baixa como evidência de preço; média como retrato de gosto nos EUA em 2023. — [CBS News](https://www.cbsnews.com/news/zillow-charcoal-gray-walls-home-value-2500)
- **Zillow, análise de 2025.** `[integral via extração do release de 17/06/2025]`. Mais de 4.200 compradores; cada um recebeu, por sorteio, imagens de uma casa em uma de 10 cores; nota composta por gostar da casa, interesse em comprar, probabilidade de visitar e preço que pagaria. Sala cinza-escuro: +US$ 2.593; quarto azul-marinho: +US$ 1.815; cozinha verde-oliva: +US$ 1.597; quarto vermelho vivo: −US$ 1.987; sala vermelho vivo: −US$ 1.820; sala amarelo vivo: −US$ 3.891; cozinha amarelo vivo: −US$ 3.915. O release não explica como o valor em dólar foi calculado nem qual é a base de comparação. Confiança: baixa a média (há sorteio de cor, o que é bom; mas é preço hipotético e a empresa tem interesse em divulgação). — [Zillow press release](https://zillow.mediaroom.com/2025-06-17-Ready-to-sell-These-paint-colors-can-boost-your-homes-sale-price)
- **Zillow, análise de 2026.** `[inacessível]` (só cobertura secundária). Cozinha cinza-chumbo cairia para cerca de US$ 1.373; outras matérias citam quarto marrom-chocolate e verde-sálvia. Números não conferidos no documento da Zillow. Confiança: baixa. — [AOL](https://www.aol.com/move-over-white-kitchens-surprising-202656793.html); [Axios](https://www.axios.com/2026/09/27/paint-color-trends-2027)

### Inferences
- O que se repete nos dois anos lidos: tons escuros e pouco saturados (cinza-chumbo, marinho, oliva) acima dos neutros claros, e cores vivas de alta saturação (amarelo, vermelho) com a maior penalidade. O padrão "saturação alta em parede grande desagrada" é mais consistente do que qualquer cor vencedora.
- O prêmio da cozinha cinza-chumbo cair de US$ 2.512 (2023) para cerca de US$ 1.373 (2026, não conferido) sugere efeito de moda.
- Para foto de Airbnb isso serve só como pista de gosto: o hóspede não compra a casa, e o projeto não altera a cor das paredes.

### Gaps
- As análises antigas da Zillow com fotos de casas efetivamente vendidas (2017–2018, "banheiro azul", "porta preta") não foram abertas nesta sessão; não as cito com números.
- Não encontrei estudo revisado por pares que ligue cor de parede a preço de venda com controle adequado.
- Nenhum dado brasileiro (ZAP, QuintoAndar, Loft) apareceu.

---

## 3. Comida: cor, apetite, sabor esperado, frescor e pedidos em apps de entrega

### Takeaway
A cor é a principal pista visual para o sabor esperado, e cor mais intensa aumenta frescor e gosto percebidos em imagens; porém o efeito sobre a intensidade real do sabor é inconsistente, e qualquer cor que não combine com o alimento reduz a vontade de comer. Em dados reais de app de entrega, imagem com nota estética mais alta está ligada a 14,5% mais pedidos do prato dentro do mesmo restaurante; os números grandes divulgados pelas plataformas são internos e não auditados.

### Cited Findings

**Cor e expectativa de sabor**

- Spence, "On the psychological impact of food colour", *Flavour* 4:21, 2015. `[parcial]` (PDF de 16 páginas obtido no arquivo de Oxford; lidos resumo, "Taste/flavour intensity", "Interim summary", "Cross-cultural differences", "Conclusions"). A cor é "a pista sensorial intrínseca mais importante" para a expectativa de sabor; mudar matiz ou saturação pode alterar expectativa e experiência. Cerca de 150 artigos já estudaram o tema. Se a cor não combina com o sabor, ocorre frustração de expectativa com valência negativa. Confiança: alta para o efeito sobre expectativa e identificação de sabor (revisão ampla, muitos laboratórios). — [Oxford ORA, PDF](https://ora.ox.ac.uk/objects/uuid:cb02358e-38f9-40ce-bf1e-d2b139b421ff); [DOI](https://dx.doi.org/10.1186/s13411-015-0031-3)
- Contraponto na mesma revisão ("Interim summary"): o efeito de intensificar a cor sobre a intensidade percebida do sabor "não é de todo claro"; há resultados nulos, e os positivos aparecem só em parte das condições. Confiança: alta de que a evidência é mista. — [Spence 2015](https://ora.ox.ac.uk/objects/uuid:cb02358e-38f9-40ce-bf1e-d2b139b421ff)
- Mesma revisão ("Conclusions"): variedade de cores no prato pode aumentar o consumo; cores "erradas" suprimem o comportamento de comer. — [Spence 2015](https://ora.ox.ac.uk/objects/uuid:cb02358e-38f9-40ce-bf1e-d2b139b421ff)

**Saturação em foto de comida**

- Liu, Wu, Yu & Huang, "Marketing online food images via color saturation: A sensory imagery perspective", *Journal of Business Research* 151, 2022, pp. 366–378. `[resumo]` (abstract via RePEc e release da Ohio State; texto pago). Dois experimentos on-line (267 e 222 participantes) simulando plataforma de pedido: imagem com saturação alta aumenta a intenção de compra, mediada em série por frescor e gosto percebidos. O efeito enfraquece quando a comida aparece em close (visualmente próxima) e quando o consumo previsto é em grupo. Limite: intenção declarada, não pedido real; a cobertura de imprensa descreve os estímulos de forma inconsistente (poke ou pizza; "130% mais saturada"). Confiança: média. — [RePEc](https://ideas.repec.org/a/eee/jbrese/v151y2022icp366-378.html); [Ohio State News](https://news.osu.edu/how-color-in-photos-can-make-food-look-tastier/)

**"Azul tira o apetite"**

- Spence, "What's the Story With Blue Steak? On the Unexpected Popularity of Blue Foods", *Frontiers in Psychology* 12:638703, 2021. `[parcial]` (primeiros 100 mil caracteres). A história do bife azul (Wheatley, 1973) é "nada mais que um mito urbano muito divulgado": a cadeia de citações termina em Wheatley, que não dá estatística nem tamanho de amostra; a origem provável é um livro de Cheskin de 1951. A evidência de que pratos, bandejas, luzes ou fundos azuis reduzem o consumo é "fraca ou anedótica, na melhor das hipóteses". Azul pode ser desejável ou repulsivo conforme o alimento. Confiança: alta de que a alegação forte não tem base. — [Frontiers](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2021.638703/full)
- Schlintl & Schienle, "Effects of Coloring Food Images on the Propensity to Eat: A Placebo Approach With Color Suggestions", *Frontiers in Psychology*, 2020. `[integral via extração]`. Dois experimentos on-line, 448 mulheres de 18 a 35 anos, imagens de doces. Exp. 1 (n = 217): colorir a comida de azul, de vermelho ou deixá-la em preto e branco reduziu a vontade de comer em relação à cor original (todos p < 0,001). Exp. 2 (n = 231): fundo branco, azul, vermelho ou cinza não teve efeito algum (cor p = 0,816). Limite: só mulheres jovens, só doces, só vontade declarada. Confiança: média. — [PMC7658407](https://pmc.ncbi.nlm.nih.gov/articles/PMC7658407)
- Cho et al., "Blue lighting decreases the amount of food consumed in men, but not in women", *Appetite*, 2015. `[resumo]` (PubMed bloqueou; dados do resultado de busca). Café da manhã, n = 112: luz azul piorou a nota de aparência e reduziu o consumo em homens, não em mulheres; intensidade de sabor e impressão geral não mudaram. Confiança: baixa (um estudo, efeito em um subgrupo). — [PubMed](https://pubmed.ncbi.nlm.nih.gov/25447013/)

**Vermelho como freio ou como estímulo**

- Genschow, Reutner & Wänke, "The color red reduces snack food and soft drink intake", *Appetite*, 2012: vermelho funcionaria como sinal de "pare". Replicações falharam: Steele & Rash (2021) e Dolezalova et al. (2021, copos); Carstairs et al. (2020) não achou efeito de cor do prato em crianças (p = 0,147 e p = 0,505). `[resumo]` (resultados de busca e atlas de replicação). Confiança: média de que o efeito não é confiável. — [FORRT Replication Atlas](https://forrt.org/flora-replication-atlas/doi/10.1016/j.appet.2011.12.023/); [Steele & Rash 2021](https://www.appstate.edu/~steelekm/documents/SteeleRash2021.pdf)
- Elliot, "Color and psychological functioning: a review of theoretical and empirical work", *Frontiers in Psychology* 6:368, 2015. `[parcial]`. Lista "vermelho influencia percepção e consumo de comida e bebida" entre os achados com pelo menos cinco laboratórios, sem direção única, e alerta para amostras pequenas e controle ruim da cor. — [Frontiers](https://www.frontiersin.org/articles/10.3389/fpsyg.2015.00368/full)

**Cor do prato e contraste**

- Piqueras-Fiszman, Alcaide, Roura & Spence, "Is it the plate or is it the food?", *Food Quality and Preference* 24, 2012, pp. 205–208. `[resumo]`. Mesma mousse de morango em prato branco ou preto, redondo, quadrado ou triangular; 53 voluntários segundo a cobertura. No prato branco a mousse foi avaliada como mais doce, mais intensa e mais apreciada; formato não teve efeito. Um estudo de acompanhamento em restaurante (Piqueras-Fiszman, Giboreau & Spence, *Flavour* 2013) achou que o efeito varia com o tipo de sobremesa. Confiança: média-baixa (amostra pequena, um alimento, efeito dependente do prato servido). — [Oxford ORA](https://ora.ox.ac.uk/objects/uuid:2ed45797-6ae6-4c4f-addd-1972e8887337); [Flavour 2013](https://link.springer.com/article/10.1186/2044-7248-2-24)

**Cor da luz sobre a comida**

- Estudo com pimentões sob LED (2013/2014, PubMed 24318125). `[resumo]`. Luz amarela deu a maior nota de aparência e de vontade de comer; luz azul, a menor; luz fraca reduziu a nota em relação a luz forte; o efeito dependeu da cor do próprio pimentão. Confiança: média-baixa. — [PubMed](https://pubmed.ncbi.nlm.nih.gov/24318125/)
- Revisão de 2025 sobre luz e carne: carne bovina é mais bem avaliada sob luz incandescente do que sob fluorescente ou vapor metálico, e isso pode enganar o julgamento de frescor. `[resumo]`. — [PMC12524125](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12524125/)

**Apps de entrega: imagem e pedidos**

- Ma, Zhang, Dou & Ling, "As Tasty as It Looks: Exploring the Impact of Image Aesthetics on Food Delivery Sales", *Journal of Electronic Commerce Research* 26(2), 2025. `[parcial]` (PDF lido: resumo, dados, Tabelas 4–5, seção 5.1). Dados de uma grande plataforma chinesa, área universitária: 5.074 imagens de pratos, 506.553 pedidos, 71 restaurantes. Estética medida por rede neural treinada em notas de 1 a 10 (no conjunto: média 5,1; mínimo 3,4; máximo 6,3). Tabela 5: coeficiente da estética sobre o log das vendas = 0,621 sem controles, 0,276 com controles, 0,145 com efeito fixo de restaurante (todos p < 0,01). Leitura dos autores: +1 ponto de estética ≈ +14,5% de vendas, ou 14,5 pedidos a mais sobre a média de 99,8 por prato ao mês; entre restaurantes, 27,6%. O efeito é reforçado por certificação da plataforma e enfraquecido quando o restaurante anuncia. Limites: correlacional (os autores usam variável instrumental como robustez); "estética" é uma nota global, não diz qual cor ou luz; uma região; 1 ponto é quase toda a faixa observada (2 desvios-padrão). Confiança: média. — [JECR, PDF](https://www.jecr.org/sites/default/files/2025vol26no2_Paper3.pdf)
- DoorDash (fonte comercial, dado interno). `[resumo]`. "Até 44% mais vendas mensais" para cardápios com fotos, de estudo interno de abr–jun/2022 com mais de 15.000 pequenos restaurantes; em 2025 a empresa passou a citar o número sem o "até". Análise interna de 2023–2025: chegar a 50% de itens com foto ≈ +13% de vendas em média. Limite: sem método público; restaurante que põe foto difere do que não põe. Confiança: baixa para o tamanho, média para a direção. — [DoorDash Merchant Learning Center](https://merchants.doordash.com/en-us/learning-center/photos); crítica em [Fstoppers](https://fstoppers.com/business/doordash-will-photograph-your-menu-free-claim-44-sales-lift-and-bar-pictures-904426)
- Proibição de imagens de pratos geradas por IA na Zomato (Índia, 18/08/2024): working paper apresentado na Boston University sugere que a restrição pode aumentar confiança e demanda. `[inacessível]` (erro 403; só o trecho da busca). Confiança: baixa. — [BU Platform Strategy, PDF](https://questromworld.bu.edu/platformstrategy/wp-content/uploads/sites/49/2026/07/1040-Dai.pdf)

**Brasil: iFood, 99Food e regras do consumidor**

- iFood, posição oficial citada em reportagem de 25/06/2025. `[integral via extração da matéria]`. A plataforma orienta que imagens geradas ou melhoradas por IA só sejam usadas quando representarem fielmente o produto entregue ("Esse cuidado é essencial para garantir uma boa experiência ao cliente"), diz ter atualizado a política de uso de imagens e que o descumprimento leva de advertência a remoção. — [TNH1](https://www.tnh1.com.br/noticia/nid/imagens-de-refeicoes-feitas-com-ia-no-ifood-irritam-consumidores/)
- Procon-SP e Idec, na mesma reportagem: imagem de IA não é proibida, mas deve mostrar o produto fielmente e trazer o aviso "meramente ilustrativa"; prato diferente do anunciado pode configurar publicidade enganosa, com direito a cumprimento da oferta, produto equivalente ou reembolso. Regras do Conar vedam publicidade que induza a erro sobre natureza e composição. — [TNH1](https://www.tnh1.com.br/noticia/nid/imagens-de-refeicoes-feitas-com-ia-no-ifood-irritam-consumidores/)
- 99Food, guia para restaurantes: fotografar de dia, perto da janela; "a luz natural deixa a comida com uma cor muito mais apetitosa que o flash". `[resumo]`. Fonte comercial, sem dados. — [99Food](https://99app.com/99food/restaurantes/guias/o-que-e-uma-boa-foto-de-prato/)
- Sebrae, e-book do setor alimentício: produto ocupando 70% a 80% do quadro; conferir as regras de fundo de cada plataforma; manter o mesmo padrão entre fotos. `[resumo]`. Recomendação prática, sem dados. — [Sebrae](https://sebrae.com.br/Sebrae/Portal%20Sebrae/Arquivos/ebook_sebrae_setor-alimenticio.pdf)

### Inferences
- A regra mais bem sustentada para foto de cardápio é: manter a cor que o cliente espera daquele alimento e deixá-la viva e limpa. Corrigir dominante de cor (luz azulada ou esverdeada sobre a comida) tem mais base do que escolher "cores que dão fome".
- Saturar um pouco tem apoio experimental, com dois freios: o efeito é menor em close, e a regra do iFood e do Procon exige fidelidade ao prato entregue. A saturação deve chegar ao que o prato real mostra sob boa luz, não além.
- A cor do fundo importou pouco quando testada isoladamente (Schlintl & Schienle, Exp. 2). O que parece contar é o contraste e a legibilidade do prato, não o matiz do fundo.
- Luz quente ou amarelada tende a favorecer a aparência da comida, mas o efeito depende da cor do alimento; a evidência é de poucos estudos pequenos.
- A proposta "melhorar sem inventar" do projeto coincide com a exigência do iFood, do Procon-SP e do Idec. Aqui o risco é jurídico e não só de reputação.

### Gaps
- **Não localizei página oficial do iFood com especificações de foto (tamanho, proporção, fundo, proibições) nem estatística oficial do tipo "item com foto vende X% mais".** As buscas só devolveram blogs de terceiros. É preciso consultar o Portal do Parceiro diretamente.
- Nenhum estudo acadêmico com dados do iFood ou de consumidores brasileiros sobre imagem e pedidos.
- Nenhum estudo com dados de Meituan, Ele.me ou Uber Eats identificado pelo nome da plataforma; o artigo do JECR não nomeia a plataforma.
- O texto completo de Liu et al. (2022) não foi lido; a manipulação exata de saturação fica sem conferência.
- Índice de reprodução de cor (IRC/CRI) da luz e frescor percebido: não encontrei experimento moderno.

---

## 4. "Vermelho e amarelo dão fome / cores de fast-food": apoiado ou convenção?

### Takeaway
É convenção. Não encontrei experimento revisado por pares mostrando que vermelho e amarelo em logotipo ou ambiente aumentem a fome; os estudos sobre vermelho e consumo apontam em direções opostas e não se replicam bem. O que existe é associação aprendida entre essa paleta e redes de fast-food.

### Cited Findings
- Nenhuma fonte primária para a alegação apareceu nas buscas; artigos populares a repetem e admitem que "a extensão do impacto da cor no apetite ainda não é totalmente compreendida". Confiança: média-alta de que não há prova (ausência após busca dirigida, mais as revisões abaixo). — [Sciencing](https://www.sciencing.com/1840260/why-fast-food-chains-use-red-yellow-logos-science-psychology)
- Vermelho já foi apresentado como freio do consumo (Genschow et al., 2012) e essa conclusão também falhou em replicações; um dos estudos achou mais consumo em prato vermelho. Ou seja, nem "vermelho dá fome" nem "vermelho tira a fome" estão estabelecidos. `[resumo]`. — [FORRT Replication Atlas](https://forrt.org/flora-replication-atlas/doi/10.1016/j.appet.2011.12.023/); [Steele & Rash 2021](https://www.appstate.edu/~steelekm/documents/SteeleRash2021.pdf)
- Colorir a comida de vermelho reduziu a vontade de comer tanto quanto colorir de azul; fundo vermelho não teve efeito (Schlintl & Schienle, 2020). `[integral via extração]`. — [PMC7658407](https://pmc.ncbi.nlm.nih.gov/articles/PMC7658407)
- Song & Yang, "Ethnic restaurants' outdoor signage: the effect of colour and name on consumers' food perceptions and dining intentions", *British Food Journal*, 2023. `[resumo]`. Letreiro azul-branco contra vermelho-amarelo: efeito principal da cor sobre saudabilidade percebida da comida e intenção de compra. Mede saudabilidade e intenção, não apetite; a direção exata não foi conferida. Confiança: baixa. — [Emerald](https://emerald.com/insight/content/doi/10.1108/BFJ-08-2021-0888/full/html)
- Um documento sem periódico (aparência de trabalho de estudante, fim de 2025) relata mais vontade de comer diante de letreiro vermelho-amarelo do que azul-verde (t(196) = 2,13; p = 0,017), efeito modesto, que os próprios autores atribuem a associações com marcas conhecidas. Não verificável; não usar como prova. Confiança: baixa. — [Google Docs](https://docs.google.com/document/d/1DtHC7BKvoWFUtPq6tFc2xT_0TnZc2LP7/export?format=pdf)
- Elliot (2015) pede "paciência e prudência" e nota que achados de cor são "provocativos e amigáveis à mídia", o que leva a exageros. `[parcial]`. — [Frontiers](https://www.frontiersin.org/articles/10.3389/fpsyg.2015.00368/full)

### Inferences
- Vermelho e amarelo funcionam como código de categoria: dizem "lanche rápido e barato" porque as grandes redes os usam há décadas. Esse reconhecimento é útil para um restaurante que quer ser lido assim, e contraproducente para quem quer parecer artesanal, saudável ou premium.
- Para o cardápio no iFood, a paleta do logotipo provavelmente pesa menos que a aparência do prato na foto, que tem evidência mais direta.

### Gaps
- O texto completo de Song & Yang (2023) e de Singh (2006), que repete alegações sobre restaurantes, não abriu.
- Não há estudo de campo que troque a cor de um restaurante ou cardápio e meça vendas.

---

## 5. Marca: cor, personalidade, intenção de compra, as estatísticas "80%" e "62–90%", e sinais de luxo

### Takeaway
A pesquisa sustenta três coisas modestas: a cor precisa parecer adequada ao tipo de produto; há associações médias entre matiz e traços de personalidade de marca, moduladas por saturação e luminosidade; e saturação baixa eleva o status percebido de marcas de luxo. As estatísticas de 80% e de 62–90% não têm estudo primário localizável e devem ser tratadas como folclore de marketing.

### Cited Findings

**Personalidade de marca e adequação**

- Labrecque & Milne, "Exciting red and competent blue: the importance of color in marketing", *Journal of the Academy of Marketing Science* 40(5), 2012, pp. 711–727 (on-line em 2011). `[resumo]` (Springer devolveu erro 503; só abstract e registros de biblioteca). Quatro estudos: Estudo 1 relaciona dez cores às dimensões de personalidade de marca de Aaker; Estudo 2 testa saturação e luminosidade como amplificadores; Estudo 3 mostra que a cor pode alterar personalidade de marca e intenção de compra; Estudo 4, simpatia e familiaridade. Fontes secundárias resumem: vermelho ligado a empolgação, azul a competência, branco a sinceridade, preto/roxo/rosa a sofisticação, saturação alta a empolgação. Esses mapeamentos por matiz não foram conferidos no artigo. Limite conhecido do desenho: logotipos fictícios e amostras dos EUA. Confiança: média para a existência das associações; baixa para qualquer número ou para a lista completa. — [DOI](https://link.springer.com/doi/10.1007/s11747-010-0245-y); [registro de biblioteca](https://econbiz.de/Record/exciting-red-and-competent-blue-the-importance-of-color-in-marketing-labrecque-lauren/10009997374)
- Bottomley & Doyle, "The interactive effects of colors and products on perceptions of brand logo appropriateness", *Marketing Theory* 6(1), 2006, pp. 63–83. `[resumo]`. Experimento 1: cores "funcionais" são julgadas mais adequadas para produtos funcionais, e cores "sensório-sociais" para produtos sensório-sociais. Experimento 2: vermelho e azul em produtos que podem ser as duas coisas. Limite: mede adequação percebida, não venda. Confiança: média. — [Cardiff ORCA](https://orca.cardiff.ac.uk/id/eprint/2579/)
- Elliot (2015): "lojas e logotipos azuis aumentam avaliações de qualidade e confiabilidade", listado entre achados com pelo menos cinco laboratórios; no mesmo texto, alerta de que croma quase nunca é estudado, a cor é mal controlada e as amostras são pequenas. `[parcial]`. Confiança: média. — [Frontiers](https://www.frontiersin.org/articles/10.3389/fpsyg.2015.00368/full)
- Elliot & Maier, "Color Psychology: Effects of Perceiving Color on Psychological Functioning in Humans", *Annual Review of Psychology* 65, 2014. `[resumo]`. A cor carrega significado e afeta afeto, cognição e comportamento, mas a literatura está em "estágio nascente" e faltam estudos de moderadores e de generalização ao mundo real antes de recomendações fortes. O significado depende do contexto (teoria da cor em contexto, Elliot & Maier, 2012). — [PubMed](https://pubmed.ncbi.nlm.nih.gov/23808916/)

**As duas estatísticas famosas**

- **"A cor aumenta o reconhecimento da marca em até 80%".** Atribuída a um "estudo da Universidade de Loyola, Maryland", sem autores, periódico ou ano. A cadeia de citações leva à página "Why Color Matters" da Colorcom, consultoria de cor (fonte comercial). `[inacessível]` (a página pediu verificação de navegador; conteúdo conhecido pelos resultados de busca). O texto muda entre repetições ("até 80%" vira "80%"; depois "uso consistente de cores"). Nenhum estudo primário encontrado. Veredito: não se sustenta como fato citável. Confiança: alta de que a origem é não verificável. — [Colorcom](https://www.colorcom.com/research/why-color-matters/); exemplo de repetição em [MarketingProfs](https://www.marketingprofs.com/articles/2013/11665/three-ways-to-juice-your-marketing-results-using-color)
- **"As pessoas julgam em 90 segundos e 62–90% desse julgamento é cor" (também "90% dos julgamentos rápidos").** A Colorcom publica a frase sem citação; outras fontes a atribuem ao "Institute for Color Research" (CCICOLOR) ou à "Color Communications Inc."; a X-Rite a chama de "regra 90/90". Singh, "Impact of color on marketing", *Management Decision* 44(6), 2006, pp. 783–789, é a via acadêmica mais citada, mas é revisão de literatura sem dados próprios, e o próprio abstract reconhece "inconsistências e controvérsias" e a falta de resultados conclusivos. `[resumo]` (PDF do autor devolveu erro 503). Trabalhos brasileiros de graduação repetem o número pela mesma cadeia. Veredito: sem estudo primário localizável; a medida ("62 a 90% de quê?") nunca é definida. Confiança: alta de que não é verificável. — [Emerald](https://www.emeraldinsight.com/doi/abs/10.1108/00251740610673332); [Colorcom](https://colorcom.com/research/why-color-matters); [X-Rite](https://www.xrite.com/page/why-accurate-color-critical)

**Luxo e premium**

- Zhou, Xiao, Yoon & Zhu, "The Color of Status: Color Saturation, Brand Heritage, and Perceived Status of Luxury Brands". `[resumo]` (registro de biblioteca; periódico e ano não confirmados nesta sessão). Sete estudos experimentais e de campo: saturação baixa aumenta o status percebido da marca de luxo, mediada pela percepção de herança e continuidade; o efeito enfraquece quando a marca destaca fundação recente e se inverte quando ela se apresenta como inovadora; afeta disposição a pagar e escolha. Confiança: média (vários estudos, mas não li o texto). — [ESCP Libraries](https://libraries.escp.eu/doc/bth/192754203)
- Cho & Suh, "Spatial Color Efficacy in Perceived Luxury and Preference to Stay: An Eye-Tracking Study of Retail Interior Environment", *Frontiers in Psychology*, 2020. `[resumo]`. Em interiores de loja, cores escuras em grande área foram percebidas como mais luxuosas que cores claras com a mesma combinação. Confiança: média-baixa (um estudo, imagens de loja). — [PMC7136482](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7136482/)
- Preto e branco: Wang et al. (2022, *Journal of Consumer Behaviour*) é citado como mostrando um relógio Tiffany percebido como mais luxuoso em preto e branco; uma dissertação de mestrado da BI Norwegian (2023, n = 145) achou efeito positivo de anúncio em preto e branco sobre luxo percebido, mediado por expertise percebida. `[resumo]`, fontes secundárias. Confiança: baixa. — [BI Open](https://biopen.bi.no/bi-xmlui/handle/11250/3108537)
- Espaço em branco: Pracejus, Olsen & O'Guinn, "How Nothing Became Something: White Space, Rhetoric, History, and Meaning", *Journal of Consumer Research* 33(1), 2006, pp. 82–90. `[resumo]`. O espaço em branco não tem significado inerente; significa o que significa por causa de uma história (minimalismo e arte corporativa do fim dos anos 1950); diretores de criação e consumidores comuns compartilham esse entendimento. Em Olsen, Pracejus & O'Guinn (*Journal of Business Research*, 2012), 31 diretores de criação citam "transmitir prestígio da marca" entre os motivos de uso. Confiança: média de que é convenção compartilhada; não há tamanho de efeito sobre preço ou venda. — [RePEc](https://ideas.repec.org/a/oup/jconrs/v33y2006i1p82-90.html); [RePEc, JBR 2012](https://ideas.repec.org/a/eee/jbrese/v65y2012i6p855-860.html)
- Contraponto: uma dissertação sobre anúncios de luxo achou intenção de compra maior com saturação alta. Mede intenção diante do anúncio, não status da marca. `[resumo]`. Confiança: baixa. — [UHasselt](https://documentserver.uhasselt.be/bitstream/1942/44042/1/7399b3e1-67ff-43d3-9c96-2fa5df778c93.pdf)

### Inferences
- "Premium" em imagem é em boa parte um código aprendido: saturação baixa, tons escuros em grande área, espaço vazio. Funciona porque o público reconhece o código, não por efeito fisiológico da cor. Códigos mudam com o tempo e com o público.
- Há uma tensão prática entre os achados: saturação baixa sinaliza luxo e herança (marca), saturação mais alta aumenta reserva de imóvel e apetite por comida (produto). Uma saída coerente é separar camadas: identidade e moldura dessaturadas, produto (prato, ambiente) com cor fiel e viva. Isso é inferência minha; nenhuma fonte testou a combinação.
- A direção "luxo e minimalismo" do projeto tem apoio para percepção de status, mas não para ocupação: no estudo do Airbnb, brilho, nitidez e saturação se ligam a mais demanda, e luz dura se liga a menos. Dessaturar ou escurecer fotos de imóvel para "parecer luxo" pode custar reservas; nenhum estudo mediu esse caso específico.
- A melhor pergunta para escolher cor de marca é "esta cor parece adequada a este tipo de negócio e o diferencia dos vizinhos?", não "o que esta cor faz as pessoas sentirem?".

### Gaps
- O texto completo de Labrecque & Milne (2012) não abriu: faltam os coeficientes por matiz, as hipóteses não confirmadas e os resultados de saturação e luminosidade.
- Dourado como sinal de luxo: nenhuma evidência experimental encontrada nestas buscas.
- A fonte primária das estatísticas de 80% e de 62–90% não foi localizada; não consegui abrir a página da Colorcom nem o PDF de Singh para citar o trecho exato.
- Periódico e ano de Zhou et al. não confirmados.

---

## 6. Diferenças culturais relevantes para o Brasil

### Takeaway
As associações entre cor e emoção são em grande parte compartilhadas entre países (similaridade média r = 0,88 em 30 nações), com ajustes locais; já a cor esperada para um sabor varia muito entre culturas. Quase toda a evidência aplicada vem dos EUA, Europa e China, e não encontrei estudos brasileiros com dados próprios nas três áreas.

### Cited Findings
- Jonauskaite et al., "Universal Patterns in Color-Emotion Associations Are Further Shaped by Linguistic and Geographic Proximity", *Psychological Science* 31(10), 2020, pp. 1245–1260. `[resumo]`. 4.598 participantes, 30 nações, 22 línguas, 20 conceitos de emoção e 12 termos de cor: similaridade média r = 0,88; a nação ainda prevê associações além do padrão universal, e países próximos em língua ou geografia se parecem mais. Não conferi se o Brasil está entre as 30 nações. Confiança: alta para o padrão geral. — [BI Open, PDF](https://biopen.bi.no/bi-xmlui/bitstream/11250/2761614/1/Jonauskaite_etal_2020_PsychScience.pdf)
- Madden, Hewett & Roth, "Managing Images in Different Cultures: A Cross-National Study of Color Meanings and Preferences", *Journal of International Marketing* 8(4), 2000, pp. 90–107. `[resumo]`. Estudo em oito países com estudantes: o gosto por preto, verde, vermelho e branco foi semelhante entre culturas; por azul, marrom, dourado, laranja, roxo e amarelo, não. Os resultados por país (inclusive se o Brasil fazia parte da amostra) não foram conferidos. Confiança: média-baixa (dados de 2000, estudantes). — [EconBiz](https://www.econbiz.de/Record/managing-images-in-different-cultures-a-cross-national-study-of-color-meanings-and-preferences/10003785591)
- Spence (2015), "Cross-cultural differences": a mesma cor de bebida gerou expectativas diferentes em jovens de Taiwan (cranberry; menta) e do Reino Unido (cereja/morango; framboesa). O significado da cor do alimento varia por idade e cultura. `[parcial]`. — [Oxford ORA](https://ora.ox.ac.uk/objects/uuid:cb02358e-38f9-40ce-bf1e-d2b139b421ff)
- Trabalhos brasileiros localizados sobre cor e marca são, em sua maioria, monografias e dissertações (UFPE sobre chocolate, UniCEUB sobre rótulos, um mapeamento teórico da ECA-USP) que revisam literatura estrangeira e, em pelo menos um caso, repetem a estatística dos "90 segundos" do Institute for Colour Research. `[resumo]`. — [ECA-USP](https://www.eca.usp.br/acervo/producao-academica/002737260.pdf); [core.ac.uk](https://core.ac.uk/download/354360183.pdf)
- Contexto regulatório brasileiro para imagem de comida: Procon-SP, Idec e Conar (ver seção 3). — [TNH1](https://www.tnh1.com.br/noticia/nid/imagens-de-refeicoes-feitas-com-ia-no-ifood-irritam-consumidores/)

### Inferences
- Para emoção genérica (claro e quente lido como acolhedor, escuro e dessaturado como sóbrio), é razoável transpor os achados internacionais ao Brasil. Para sabor esperado, preferência de cor de ambiente e códigos de luxo, a transposição é incerta.
- As análises da Zillow refletem gosto de compradores dos EUA; tons escuros em parede podem ser lidos de outro modo num país tropical com imóveis menores e mais luz. Isso é hipótese, sem dado.
- No Brasil o código vermelho-amarelo de lanche rápido é reforçado pelas mesmas redes globais e pelo próprio vermelho do iFood; é plausível que funcione como código de categoria aqui também.
- A falta de dados brasileiros é uma oportunidade para a empresa: testes A/B próprios (antes e depois de trocar fotos, com taxa de clique, reservas ou pedidos) valeriam mais que qualquer estatística importada.

### Gaps
- Nenhum estudo brasileiro revisado por pares com dados de comportamento (reservas, pedidos, vendas) em função de cor ou qualidade de imagem foi encontrado.
- Participação do Brasil em Jonauskaite et al. (2020) e em Madden et al. (2000), e os resultados específicos do país, não foram conferidos.
- Não busquei em SciELO nem no Portal de Periódicos da CAPES com termos em português além do registrado abaixo.

---

## Registro de buscas e de acesso (24/12/2026)

**Principais consultas feitas**

- Zhang Lee Singh Srinivasan "What makes a good image" Airbnb demand analytics interpretable image features
- Airbnb verified photos 8.98% occupancy image attributes "rule of thirds" "diagonal dominance" "warm hue"
- Airbnb listing photos misleading guest disappointment expectation disconfirmation study edited photos reviews
- Airbnb official photography tips hosts natural light declutter cover photo professional photography bookings percent
- Airbnb fotos anúncio demanda estudo Brasil Rio de Janeiro São Paulo imagens qualidade preço diária pesquisa acadêmica
- Zillow paint color analysis sale price charcoal gray kitchen 2024 2025; Zillow 2026 paint color analysis press release methodology
- Spence "On the psychological impact of food colour" Flavour 2015 blue appetite
- Piqueras-Fiszman Spence plate colour white black strawberry mousse sweetness 2012
- color saturation food photo freshness tastiness purchase "Journal of Business Research" Liu Ohio State
- food delivery platform images demand study menu photos orders DoorDash Uber Eats Meituan
- online food ordering dish photos effect on sales field data Meituan Ele.me image aesthetics orders
- "Feast Your Eyes" image features sales UberEats study
- DoorDash merchants photos "44%" more monthly sales item photos study 2022 official
- iFood parceiros fotos cardápio guia regras imagem; site:parceiros.ifood.com.br fotos cardápio; iFood blog parceiros itens com foto vendem mais
- red yellow fast food colors hunger "ketchup and mustard theory" evidence study
- restaurant sign red yellow color appetite desire to eat experiment
- Genschow Reutner Wänke 2012 "The color red reduces snack food and soft drink intake" replication
- lighting color temperature food appearance appetizing study warm light CRI perceived freshness
- Labrecque Milne 2012 "Exciting red and competent blue" hue saturation value brand personality findings (três variações)
- Bottomley Doyle 2006 "interactive effects of colors and products on perceptions of brand logo appropriateness"
- Singh 2006 "Impact of color on marketing" "62-90" Institute for Color Research criticism
- "color increases brand recognition by 80%" origin Loyola University Maryland
- "90%" snap judgments color "Institute for Color Research" CCICOLOR original source
- Elliot Maier "color psychology" Annual Review 2014 conclusions
- luxury brand color black low saturation white space perceived luxury; Zhou Xiao Yoon Zhu color saturation luxury brand status heritage; Pracejus Olsen O'Guinn 2006 white space
- Madden Hewett Roth 2000 "Managing images in different cultures" color meanings Brazil
- Jonauskaite 2020 "Universal patterns in color-emotion associations" 30 nations
- estudo cores marca consumidor brasileiro significado das cores pesquisa acadêmica percepção cor embalagem

**Fontes que não abriram (erro do servidor ou acesso pago)**

- Springer (Labrecque & Milne 2012; página da *Flavour*): erro 503. Spence 2015 foi obtido pelo arquivo de Oxford.
- INFORMS (Zhang et al. 2022, texto completo): erro 403. Apêndice na CMU e dissertação de Zhang (CMU): erro de conexão e 404.
- Zillow (página "best paint colors" e release de 2023): erro 403. Release de 2025 abriu.
- Colorcom "Why Color Matters": tela de verificação de navegador.
- PDF de Singh 2006 no site do autor: erro 503.
- PubMed e PMC (Elliot 2015 no PMC; Cho et al. 2015): tela de verificação. Elliot 2015 foi lido no site da Frontiers.
- Tecnoblog (matéria sobre IA no iFood): erro 403. Working paper da Boston University sobre a Zomato: erro 403.
- ScienceDirect (Liu et al. 2022; Piqueras-Fiszman et al. 2012; He et al. 2023): não tentado além do abstract, por serem pagos.
