# Harmonia de cores: teoria clássica comparada com a evidência experimental (notas de 24/12/2026)

**Como ler estas notas**

- Cada achado traz: fonte, o que mostra, limite ou contraponto, **confiança** (alta, média, baixa) e **leitura** (integral, parcial, só resumo, inacessível).
- "Resumo de busca" quer dizer que só vi o trecho devolvido pelo buscador, não a página. Vale menos que uma leitura direta.
- Tudo o que não consegui abrir ou confirmar está em "Lacunas". Nada foi inventado. O que vem só da minha memória de treino está marcado como tal e não deve ser citado como fato sem conferência.
- Termos: **matiz** = a cor no círculo (vermelho, azul...); **luminosidade** = quão clara ou escura; **croma/saturação** = quão viva ou acinzentada. **Harmonia** = as cores "combinam, pertencem juntas". **Preferência** = "gosto do conjunto". **Contraste/atenção** = uma cor salta sobre a outra. São três coisas diferentes, e a confusão entre elas explica quase toda a divergência entre a teoria clássica e os experimentos.

---

## 1. O que os estudos empíricos dizem que torna um par de cores harmonioso ou preferido?

### Takeaway
Quatro fatores se repetem nos experimentos: matiz parecido (ou igual), croma parecido, luminosidade diferente (diferença pequena prejudica) e conjunto mais claro. O gosto pelas cores isoladas pesa na preferência, mas quase nada na harmonia. Os modelos explicam bem a média do grupo e mal o indivíduo; a harmonia varia mais entre culturas do que a emoção associada à cor.

### Cited Findings

**Schloss & Palmer (2011), "Aesthetic response to color combinations: preference, harmony, and similarity", Attention, Perception, & Psychophysics 73:551–571.** Leitura: parcial ampla (introdução, Experimentos 1–4 e final da discussão geral, via PMC; um trecho do meio da discussão não foi lido). Confiança: alta nos números abaixo (texto aberto, lido direto).
- Definições (Introdução): preferência do par = "how much an observer likes a given pair of colors as a Gestalt, or whole"; harmonia = "how strongly an observer experiences the colors in the combination as going or belonging together"; preferência figural = quanto se gosta da cor da figura vista contra o fundo — [PMC3037488](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488)
- Método: 48 participantes (24 homens, 24 mulheres), 32 cores (8 matizes × 4 "cortes": saturado, claro, apagado, escuro), 992 pares figura-fundo (quadrado pequeno dentro de quadrado grande) — [PMC3037488](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488)
- Preferência (Exp. 1): "pair preferences decrease monotonically as a function of the difference in hue between figure and ground". O melhor modelo com variáveis Munsell explicou 53,5% da variância: pares preferidos são mais frios, de matiz parecido e com contraste de luminosidade. A preferência pelas cores isoladas explicou 21,7% — [PMC3037488](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488)
- Harmonia (Exp. 2): "Harmony ratings were highest for each pair when the figure and ground hues were the same" e caem conforme a diferença de matiz cresce. A preferência pelas cores isoladas explicou só 1,4% da harmonia — [PMC3037488](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488)
- Preferência e harmonia correlacionam r = +0,79 na média do grupo, mas a correlação individual foi de +0,75 a −0,03: há pessoas que não preferem o harmonioso. A concordância entre observadores foi maior para harmonia (r = +0,51) que para preferência (r = +0,36) — [PMC3037488](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488)
- Similaridade (Exp. 3) correlaciona +0,83 com harmonia e +0,55 com preferência. A similaridade cai com contraste de luminosidade (r = −0,23), enquanto a harmonia sobe um pouco (r = +0,10). "Harmony ratings do not depend strongly on lightness contrast"; o contraste de luminosidade pesa mais na preferência — [PMC3037488](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488)
- Modelo final da preferência do par: 82,6% da variância (harmonia 62,3%; preferência figural sobre o fundo colorido 12,3%; preferência pela cor de fundo 8%) — [PMC3037488](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488)
- Saturação: figuras saturadas foram as mais preferidas; **fundos saturados foram os menos preferidos**; figura clara sobre fundo escuro foi preferida (Exp. 4) — [PMC3037488](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488)
- Treino em cor: quem tinha treino formal moderado preferia mais os pares harmoniosos (relação quadrática, F(1,47) = 7,58, p < 0,01) — [PMC3037488](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488)
- Limites declarados: estímulos são quadrados concêntricos numa tela; os autores dizem poder inferir pouco sobre as causas; dados preliminares sugerem que trios são em grande parte previstos pelos pares; formas com significado (o exemplo deles é uma cenoura) podem mudar o resultado. Amostra de uma universidade americana — [PMC3037488](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488)

**Ou & Luo (2006), "A colour harmony model for two-colour combinations", Color Research & Application 31(3):191–204, DOI 10.1002/col.20208.** Leitura: **artigo original inacessível** (página do Zendy veio vazia). O que segue vem de resumo de busca e de uma patente dos mesmos autores que reproduz o modelo. Confiança: alta na estrutura e nas direções (três fontes independentes concordam); **média-baixa nas constantes** (ver aviso).
- Método: 1.431 pares gerados de 54 cores escolhidas sistematicamente no espaço CIELAB; harmonia julgada em escala de 10 categorias, de "extremely harmonious" a "extremely disharmonious"; modelo testado em conjunto de dados independente com desempenho "satisfactory" (resumo de busca do abstract) — [Zendy, registro do artigo](https://zendy.io/title/10.1002/col.20208)
- Modelo, como reproduzido na patente US 8,427,498 B2 (Ou, Luo, Chong, Minchew; concedida em 2013), que cita o artigo de 2006 como origem — [Google Patents US8427498B2](https://patents.google.com/patent/US8427498B2/en):
  - CH = H_C + H_L + H_H
  - H_C = 0,04 + 0,53·tanh(0,8 − 0,045·ΔC), com ΔC = [(ΔH*ab)² + (ΔC*ab / 1,46)²]^½ → harmonia cai quando matiz e croma se afastam
  - H_L = H_Lsum + H_ΔL; H_Lsum = 0,3 + 0,5·tanh(−4 + 0,029·L_sum), L_sum = L1* + L2* → quanto mais claro o par, melhor; H_ΔL = 0,14 + 0,15·tanh(−2 + 0,2·ΔL), ΔL = |L1* − L2*| → diferença de luminosidade pequena penaliza
  - H_H = H_SY1 + H_SY2; H_SY = E_C·(H_S + E_Y); E_C = 0,5 + 0,5·tanh(−2 + 0,5·C*ab); H_S = −0,08 − 0,14·sin(h_ab + 50°) − 0,07·sin(2·h_ab + 90°); E_Y = [(0,22·L* − 12,8)/10]·exp{(90° − h_ab)/10 − exp[(90° − h_ab)/10]}
  - **Aviso sobre as constantes:** a extração do texto da patente veio truncada em pontos. Ela devolveu "0,45·ΔC" numa leitura e "0,045·ΔC" em outra (resumo de busca de outra cópia da patente). Minha memória de treino do artigo diz 0,045 e, para H_Lsum, "0,28 + 0,54·tanh(−3,88 + 0,029·L_sum)" em vez de "0,3 + 0,5·tanh(−4 + ...)". Não consegui abrir o artigo para decidir. **Não usar as constantes em cálculo sem conferir o original.**
- Princípios enunciados na patente: (a) matiz e croma iguais: "Any two adjacent colors varying only in lightness tend to appear harmonious when combined together"; (b) luminosidade alta ajuda; (c) luminosidade desigual: diferença abaixo de cerca de 15 unidades CIELAB pode reduzir a harmonia; (d) efeito do matiz: azul é o que mais tende a harmonizar e vermelho o que menos; amarelos claros harmonizam mais que amarelos escuros — [Google Patents US8427498B2](https://patents.google.com/patent/US8427498B2/en)
- Limite: observadores e contexto de laboratório (amostras de cor uniformes lado a lado); patente é documento comercial, não revisão por pares. Szabó aponta que os experimentos de Ou foram feitos com observadores do Extremo Oriente (tese de Szabó, p. 2-3) — [Szabó, teses de doutorado, Univ. da Panônia, 2011](https://konyvtar.uni-pannon.hu/doktori/2012/Szabo_Ferenc_theses_hu.pdf)

**Ou e colegas, modelo "universal" (Color Research & Application, vol. 37, 2012, segundo o buscador).** Leitura: só resumo de busca. Confiança: média.
- Dados de 12 regiões do mundo mais o Reino Unido. O novo modelo de harmonia teve correlação média 0,72 com os dados; os modelos de emoção tiveram 0,78 (quente/frio), 0,80 (pesado/leve) e 0,81 (ativo/passivo). Os princípios de matiz parecido, croma parecido, diferença de luminosidade e luminosidade alta foram "partly agreed" pelos observadores de cada região; a emoção associada à cor é mais independente de cultura do que a harmonia — [capítulo "Color emotion and color harmony", Handbook of Color Psychology, Cambridge](https://www.cambridge.org/core/books/handbook-of-color-psychology/color-emotion-and-color-harmony/7DA0A945EACBFE0B448409E1DEE064BB) (atribuição do trecho pelo buscador; o título exato e o ano do artigo não foram confirmados por mim)

**Szabó, Bodrogi & Schanda (2010), "Experimental modeling of colour harmony", Color Research & Application 35(1):34–49, DOI 10.1002/col.20558.** Leitura: artigo inacessível; li o livreto de teses de doutorado de Szabó (em húngaro, integral, 5 páginas de conteúdo) e resumo de busca do abstract. Confiança: alta no desenho do estudo, **sem dados sobre direções dos fatores**.
- Harmonia avaliada em escala de 11 pontos, de −5 (totalmente desarmonioso) a +5 (totalmente harmonioso); fórmulas preveem a harmonia a partir de matiz, croma e luminosidade CIECAM02 para combinações de duas e três cores; os autores compararam com as teorias clássicas e fizeram testes suplementares com amostras Munsell reais — [Zendy, registro do artigo](https://zendy.io/title/10.1002/col.20558)
- As teses confirmam: quatro modelos por regressão para duas ou três cores; a harmonia percebida de um mesmo conjunto **muda com a fonte de luz**, e é mais sensível a deslocamentos não sistemáticos de croma (teses 1 e 2, p. 4-5) — [Szabó, teses, 2011](https://konyvtar.uni-pannon.hu/doktori/2012/Szabo_Ferenc_theses_hu.pdf)

**Gao, X.P. (orientador Xin, J.H.), tese de doutorado, Hong Kong Polytechnic University (ano não identificado no trecho lido; publicações listadas até 2007).** Leitura: parcial (resumo, revisão de literatura cap. 2, trecho do cap. 4). Confiança: média (20 estudantes chineses; tese, não artigo).
- 20 estudantes chineses; padrões lado a lado (SS) e centro-fundo (CB). Modelos explicaram 72,6% (SS) e 66,3% (CB) da variância. "Hue difference is the primary influential factor on color harmony of SS patterns, while lightness difference is of the most importance for CB patterns." Harmonia cresce com a luminosidade total nos dois casos (Abstract) — [tese PolyU](https://theses.lib.polyu.edu.hk/bitstream/200/3321/1/b21458911.pdf)
- Cap. 4: "patterns whose component colors have similar hues are more harmonious, while those have complementary colors are more unharmonious", em acordo com Nayatani (1967, 1969), Sivik & Taft (1992), Chuang & Ou (2001) e Ou & Luo (2003) — [tese PolyU](https://theses.lib.polyu.edu.hk/bitstream/200/3321/1/b21458911.pdf)
- A harmonia de trios lado a lado sobre cinza pode ser prevista pela dos três pares que os compõem; com fundo cromático a previsão fica difícil (Abstract) — [tese PolyU](https://theses.lib.polyu.edu.hk/bitstream/200/3321/1/b21458911.pdf)
- **Contra-evidência registrada na revisão (cap. 2, p. 21-22):** os resultados históricos são inconsistentes. Granger (1955) relatou que a preferência crescia com o intervalo de matiz, com complementares como os mais favorecidos. Sobre luminosidade: Granger e Sivik & Taft acharam intervalo pequeno preferido; Pieters (1979) e Levelt acharam o oposto; Ou & Luo acharam diferença mediana e soma alta. Sobre croma: Granger e Ou & Luo, intervalo pequeno; Levelt e Pieters, soma de croma alta "mais bonita". Sivik & Taft acharam influência muito pequena da preferência por cor isolada — [tese PolyU](https://theses.lib.polyu.edu.hk/bitstream/200/3321/1/b21458911.pdf)

### Inferences
- Regra operacional que os dados sustentam: para duas cores "combinarem", mantenha o matiz igual ou vizinho e o nível de croma parecido, e separe pela luminosidade (uma clara, uma escura). É exatamente a paleta tom sobre tom com um degrau claro-escuro.
- "Combinar" e "agradar" andam juntos na média (r = +0,79), mas o cliente individual pode discordar. Para trabalho comercial, harmonia é a aposta mais segura porque as pessoas concordam mais sobre ela (r = +0,51 contra +0,36).
- A divergência entre Granger (1955) e os estudos posteriores provavelmente vem da pergunta feita: quem pergunta "qual prefere?" mede também gosto pelas cores isoladas e contraste; quem pergunta "combina?" mede similaridade. Schloss & Palmer mostram isso dentro de uma única amostra.
- O resultado de Szabó sobre fonte de luz importa para foto de interior: um conjunto que combina sob luz do dia pode deixar de combinar sob lâmpada, porque os cromas se deslocam de forma desigual. Em edição, corrigir o balanço de branco antes de julgar a paleta.

### Gaps
- Não abri o texto de Ou & Luo (2006) nem de Szabó, Bodrogi & Schanda (2010); as direções dos fatores no modelo de Szabó (sinal do efeito de diferença de matiz, luminosidade e croma) ficam **sem fonte**. Minha memória de treino diz que eles também acharam matiz igual ou próximo mais harmonioso, mas não confirmei.
- Modelos de três cores de Ou et al. (abordagem aditiva pelos pares): só tenho a confirmação indireta de Gao e a nota preliminar de Schloss & Palmer. O artigo específico de Ou não foi localizado.
- Nemcsics (sistema Coloroid e a série "Experimental determination of laws of color harmony"): apareceu um resultado de busca da Parte 7, mas não abri nada. Sem achados citáveis.
- Não achei estudo de harmonia com amostra brasileira.

---

## 2. Onde as regras clássicas do círculo cromático concordam ou discordam dos experimentos? "Complementares são harmoniosas" se sustenta?

### Takeaway
A parte "análoga/monocromática" da teoria clássica é confirmada; a parte "complementares são harmoniosas" não é, quando a pergunta é harmonia ou preferência do conjunto. O que os experimentos confirmam para cores opostas é outra coisa: a figura fica mais apreciada e mais destacada sobre um fundo de matiz contrastante. Complementar serve para chamar atenção num ponto, não para fazer o conjunto "combinar".

### Cited Findings
- Chevreul (1839; trad. inglesa de J. Spanton, ed. 1861), lei do contraste simultâneo, §16: duas cores contíguas "appear as dissimilar as possible, both with regard to their optical composition and their depth of tone"; §17: "the complementary of *o* is added to *p*, and the complementary of *p* is added to *o*". Leitura: parcial (até §168). Confiança: alta na citação — [Project Gutenberg, eBook 76939](https://www.gutenberg.org/ebooks/76939)
- Chevreul distinguiu harmonias de análogos e harmonias de contraste; Schloss & Palmer testaram as duas e acharam apoio para a primeira, mas não para matizes contrastantes, nem na preferência do par nem na harmonia. Não houve aumento geral de preferência ou harmonia para complementares; laranja-azul foi o único par complementar "de pintor" preferido acima dos vizinhos. Confiança: alta — [PMC3037488](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488)
- "The increase in figural color preference as perceived similarity decreases is the first evidence we have obtained that preference of any sort increases as hue contrast increases" (Exp. 4). Os autores concluem que a "harmonia de contraste" da teoria da arte descreve a preferência figural, não a harmonia do par; figuras quentes sobre fundos frios foram especialmente preferidas — [PMC3037488](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488)
- Conclusão geral dos autores: "We have provided strong empirical evidence that these three types of judgments are indeed different" — [PMC3037488](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488)
- Tabela 2.1 da tese de Gao resume as regras atribuídas a Chevreul ainda em uso: complementares "provide high color contrast"; meio-complementares (split) "contrast, but not as strongly as complementary colors". A tese registra que Itten (1970) considerava harmoniosos os complementares do círculo de 12 cores e que Itten, Munsell e Ostwald partiram de experiência pessoal e de ordenação geométrica, não de experimento. Leitura: parcial. Confiança: média (fonte secundária) — [tese PolyU](https://theses.lib.polyu.edu.hk/bitstream/200/3321/1/b21458911.pdf)
- Moon & Spencer (1944): medida estética M = O/C (elementos de ordem divididos por complexidade); intervalos classificados em identidade, similaridade, ambiguidade e contraste, com a tese de que intervalos "ambíguos" desagradam. Crítica: Pope (1944) chamou as afirmações de simplificadas demais e inconsistentes com a prática; Sivik & Hård (1994) apontaram que o modelo se apoia nas regras clássicas, não em base científica. A tese fala em "weak theoretical basis and insufficient experiment supporting". Confiança: média (secundária) — [tese PolyU](https://theses.lib.polyu.edu.hk/bitstream/200/3321/1/b21458911.pdf)
- Revisão de Westland, Laycock, Cheung, Henry & Mahyar (2007), "Colour harmony", Colour: Design & Creativity 1:1–15 (Univ. de Leeds): pergunta se existem leis fundamentais de harmonia e cita Granville, para quem moda e modismo decidem em grande parte o que é harmonioso. Leitura: só resumo de busca. Confiança: baixa-média — [cópia em site de terceiros](https://n.gst.elementfx.com/dl/colour-harmony)
- Uma tese de Sheffield, citada pelo buscador, afirma sobre as teorias testadas experimentalmente que nenhuma foi aceitável para prever harmonia com precisão. Leitura: só resumo de busca. Confiança: baixa — [core.ac.uk](https://core.ac.uk/download/100025.pdf)

**Quadro de concordância (síntese minha a partir das fontes acima)**

| Esquema clássico | O que a teoria diz | O que os experimentos mostram | Veredito |
|---|---|---|---|
| Monocromático (um matiz, vários claros/escuros) | Harmonioso | É o topo da harmonia: mesmo matiz dá a nota mais alta (Schloss & Palmer); "varying only in lightness" (Ou & Luo) | Confirmado |
| Análogo (matizes vizinhos) | Harmonioso | Harmonia e preferência caem de forma contínua com a distância de matiz; vizinhos ficam perto do topo | Confirmado |
| Complementar (opostos) | Harmonioso (Itten, Chevreul "de contraste") | Sem ganho de harmonia nem de preferência do par; é o extremo de baixa harmonia em Gao. Ganho só na preferência figural e no destaque | Não confirmado como harmonia; válido como contraste |
| Meio-complementar e triádico | Harmoniosos por geometria | Nenhum estudo lido testou a geometria em si. Pela lógica aditiva dos pares, três matizes distantes somam três pares de baixa harmonia | Sem apoio direto; provável baixa harmonia se os três forem saturados |
| Moon & Spencer (intervalos "ambíguos" ruins) | Zonas boas e ruins no círculo | Curva monotônica: não aparecem zonas ruins intermediárias seguidas de melhora nos opostos | Não confirmado |

### Inferences
- A frase correta para um leigo: "cores opostas não combinam, elas se destacam". Use o oposto como acento pequeno quando quiser que um objeto salte; não use para dois grandes blocos.
- Esquemas geométricos (triádico, tétrade) são receitas de variedade, não de harmonia. Só funcionam na prática quando se rebaixa o croma ou se dá a um matiz a área dominante, o que já é outra regra (proporção e croma parecido).
- Laranja-azul como exceção é coerente com a preferência por pares frios e com figura quente sobre fundo frio. Para fotos de interior com madeira (laranja-amarelado) e acento azul discreto, é o único par de opostos com algum apoio; ainda assim a amostra é americana.

### Gaps
- Não li Itten ("The Art of Color"), Munsell ("A Grammar of Color") nem Albers no original; o que consta deles aqui vem de fontes secundárias. Números de página do original não foram obtidos.
- Não achei experimento que teste diretamente triádico ou meio-complementar contra controles aleatórios.
- A revisão de Westland et al. (2007) e o artigo de O'Connor sobre harmonia (que lembro de memória, sem conferência) não foram abertos.

---

## 3. Quais combinações são julgadas de forma consistente como desagradáveis ou "brigando", e por quê?

### Takeaway
Com apoio experimental: matizes distantes, cromas desiguais, luminosidades quase iguais, par escuro, fundo saturado e presença de vermelho saturado como parceiro. Sem apoio experimental localizado, apenas convenção profissional ou raciocínio: mistura de brancos quentes e frios e de neutros quentes e frios, e "vibração" de cores de igual luminosidade.

### Cited Findings
- Matizes distantes: harmonia e preferência caem de forma monotônica com a diferença de matiz. Confiança: alta — [PMC3037488](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488); confirmado de forma independente em [tese PolyU](https://theses.lib.polyu.edu.hk/bitstream/200/3321/1/b21458911.pdf)
- Luminosidade quase igual: diferença abaixo de cerca de 15 unidades CIELAB reduz a harmonia; cores escuras (soma de luminosidade baixa) reduzem; croma desigual reduz. Confiança: média (via patente) — [Google Patents US8427498B2](https://patents.google.com/patent/US8427498B2/en)
- Vermelho é o matiz que menos tende a harmonizar e azul o que mais; amarelo escuro (tom de mostarda-oliva) harmoniza menos que amarelo claro. Confiança: média — [Google Patents US8427498B2](https://patents.google.com/patent/US8427498B2/en)
- Fundos saturados foram os menos preferidos; pares mais frios foram preferidos aos mais quentes. Confiança: alta — [PMC3037488](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488)
- Contraponto: em Granger (1955) a preferência crescia com o intervalo de matiz; Levelt e Pieters (1979) acharam mais "bonitos" os pares com soma de croma alta. Confiança: média (secundária) — [tese PolyU](https://theses.lib.polyu.edu.hk/bitstream/200/3321/1/b21458911.pdf)
- Borda entre cores de mesma luminância: fontes didáticas dizem que não percebemos bem o contorno quando objeto e fundo têm a mesma luminância e que a área pode "vibrar"; a explicação costuma ser atribuída a Livingstone & Hubel (1987, 1988). Uma crítica de 2012 contesta a versão forte dessa explicação (via magnocelular "cega para cor"). Leitura: só resumo de busca. Confiança: baixa-média no mecanismo; o efeito visual é fácil de reproduzir — [crítica em Behavior Research Methods, 2012](https://link.springer.com/article/10.3758/s13428-012-0290-1); [WebExhibits, Color Art](https://www.webexhibits.org/colorart/anuszkiewicz.html)
- Luz muda o veredito: a harmonia de um mesmo conjunto se distorce sob fontes de luz que deslocam as cores de forma não sistemática, sobretudo no croma. Confiança: alta (tese lida) — [Szabó, teses, 2011](https://konyvtar.uni-pannon.hu/doktori/2012/Szabo_Ferenc_theses_hu.pdf)

### Inferences
- "Muitos matizes saturados juntos falham": não achei teste direto, mas decorre de três achados: cada par de matizes distantes tem baixa harmonia, trios são em grande parte a soma dos pares, e fundo saturado é o menos preferido. Confiança da inferência: média.
- "Branco quente ao lado de branco frio" e "cinza frio ao lado de bege": **não achei experimento**. A explicação plausível combina dois achados: (a) são cores de luminosidade quase igual e matiz diferente, a zona que o modelo de Ou & Luo penaliza; (b) pelo contraste simultâneo de Chevreul, cada uma empurra a outra para o oposto, de modo que o branco quente parece amarelado/sujo e o frio parece azulado. É raciocínio, não dado. Confiança: baixa-média.
- Par "que briga" típico previsto pelos modelos: vermelho saturado com verde saturado de mesma luminosidade (matiz oposto, ΔL pequeno, vermelho presente, croma alto nos dois).
- O que salva um par ruim, em ordem de eficácia provável: separar a luminosidade; igualar o croma rebaixando o mais vivo; reduzir a área de um deles; interpor um neutro.

### Gaps
- Sem estudo localizado sobre mistura de subtons (brancos e neutros quentes e frios) em interiores.
- Sem estudo localizado que meça desconforto ou "vibração" em pares equiluminantes saturados com observadores comuns; o que existe nas buscas é material didático.
- Número máximo de matizes numa paleta: nenhuma fonte empírica encontrada. "Até três" é convenção.

---

## 4. Limites de legibilidade e acessibilidade para texto sobre cor

### Takeaway
O padrão é o WCAG 2.2 do W3C: 4,5:1 para texto normal e 3:1 para texto grande e para elementos gráficos essenciais (nível AA). A razão mede só diferença de luminância; diferença de matiz não conta. Cerca de 8% dos homens e 0,4% das mulheres de origem europeia têm deficiência vermelho-verde, por isso cor nunca pode ser o único sinal.

### Cited Findings
Todas as citações WCAG: W3C, "Web Content Accessibility Guidelines (WCAG) 2.2", Recomendação. Leitura: parcial dirigida (critérios 1.4.1, 1.4.3, 1.4.6, 1.4.11 e glossário). Confiança: alta. Os trechos em inglês são literais; as notas do glossário estão parafraseadas.
- 1.4.3 Contrast (Minimum), nível AA: "The visual presentation of text and images of text has a contrast ratio of at least 4.5:1, except for the following:" / Large Text: "Large-scale text and images of large-scale text have a contrast ratio of at least 3:1;" / Incidental: "Text or images of text that are part of an inactive user interface component, that are pure decoration, that are not visible to anyone, or that are part of a picture that contains significant other visual content, have no contrast requirement." / Logotypes: "Text that is part of a logo or brand name has no contrast requirement." — [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- 1.4.6 Contrast (Enhanced), nível AAA: "contrast ratio of at least 7:1", e 4,5:1 para texto grande, com as mesmas exceções — [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- 1.4.11 Non-text Contrast, nível AA: "The visual presentation of the following have a contrast ratio of at least 3:1 against adjacent color(s):" componentes de interface e "Parts of graphics required to understand the content" — [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- 1.4.1 Use of Color, nível A: "Color is not used as the only visual means of conveying information, indicating an action, prompting a response, or distinguishing a visual element." — [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- Glossário, contrast ratio: "(L1 + 0.05) / (L2 + 0.05)", com L1 a luminância relativa da cor mais clara e L2 a da mais escura; "Contrast ratios can range from 1 to 21 (commonly written 1:1 to 21:1)." — [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- Glossário, relative luminance (sRGB): "L = 0.2126 * R + 0.7152 * G + 0.0722 * B"; cada canal (valor de 8 bits ÷ 255) é linearizado: se ≤ 0,04045, divide-se por 12,92; senão, ((valor + 0,055)/1,055)^2,4. O limiar era 0,03928 antes de maio de 2021, sem efeito prático — [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- Glossário, large scale: pelo menos 18 pontos, ou 14 pontos em negrito; "14 and 18 point is roughly equivalent to 1.2 and 1.5 em". Fontes de traço muito fino são mais difíceis de ler em contraste baixo (nota 1) — [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- Daltonismo: Birch (2012), "Worldwide prevalence of red-green color deficiency", JOSA A 29(3):313–320: cerca de 8% dos homens e cerca de 0,4% das mulheres entre caucasianos europeus; 4% a 6,5% em homens de etnia chinesa e japonesa. Leitura: só resumo (abstract via buscador). Confiança: alta no 8%; o valor feminino aparece como 0,4% em Birch e 0,5% (1 em 200) no MedlinePlus — [PubMed 22472762](https://pubmed.ncbi.nlm.nih.gov/22472762/); confirmação independente: "about 1 in 12 males and 1 in 200 females" de ascendência norte-europeia — [MedlinePlus Genetics](https://medlineplus.gov/genetics/condition/color-vision-deficiency)
- Contraponto experimental ao foco exclusivo em luminância: Legge, Parish, Luebker & Wurm (1990), "Psychophysics of reading. XI. Comparing color contrast and luminance contrast", JOSA A 7(10):2002–2010: com contraste de cor alto, leitores de visão normal leem tão rápido quanto com contraste de luminância alto (>300 palavras/min); com os dois presentes não há soma, vale o que der maior velocidade. Para baixa visão, não houve vantagem do contraste de cor, e com letras de 6° todos leram melhor com contraste de luminância. Leitura: só resumo de busca (8 sujeitos normais, 10 de baixa visão). Confiança: média — [Optica/JOSA A](https://opg.optica.org/abstract.cfm?URI=josaa-7-10-2002); [reprint, laboratório Legge](https://legge.dl8.umn.edu/sites/legge.psych.umn.edu/files/files/media/legge90_psychophysics_of_reading._xi._comparing_luminance_and_color_contrast.pdf)

### Inferences
- Cálculos meus com a fórmula do WCAG (não são citações): branco sobre vermelho puro #FF0000 ≈ 4,0:1 (reprova para texto normal, passa para texto grande); amarelo puro #FFFF00 sobre branco ≈ 1,07:1 (ilegível); preto sobre amarelo puro ≈ 19,6:1. Conferir cada par real numa calculadora de contraste antes de publicar.
- Para cardápio: preço e descrição são texto normal, logo 4,5:1. Texto sobre foto de comida só é seguro com uma faixa ou placa de cor sólida por trás; a exceção "part of a picture" do WCAG não cobre texto informativo colocado por cima.
- Vermelho contra verde de luminosidade parecida falha duas vezes: razão de contraste baixa e confusão para os cerca de 8% de homens com deficiência vermelho-verde. Marcar "picante", "vegano", "promoção" com ícone ou palavra, não só com cor.
- Legge et al. indicam que contraste de matiz ajuda leitores de visão normal, mas não os de baixa visão. A regra prática continua sendo garantir a luminância.
- As fotos de imóvel entregues ao cliente não levam texto (regra do projeto), então esta seção vale para cardápios, identidade visual e sites.

### Gaps
- O WCAG é norma para conteúdo web; não achei norma equivalente para cardápio impresso ou imagem de aplicativo de entrega. Aplicar por analogia.
- Prevalência de daltonismo na população brasileira: não pesquisada; Birch indica que a prevalência varia por ancestralidade.
- Não verifiquei o estado do WCAG 3 (método de contraste alternativo APCA); em 24/12/2026 a referência normativa que abri é a 2.2.

---

## 5. Como os designers de interiores justificam regras como 60-30-10? Há evidência ou é convenção? Estudos de cor em interiores

### Takeaway
60-30-10 é convenção profissional sem origem documentada e sem teste direto encontrado. Um estudo com imagens de salas dá apoio parcial à ideia geral: cor quente ou fria em 10% das paredes foi julgada mais espaçosa e mais bonita do que em 50% ou 100%. Superfícies mais claras fazem o ambiente parecer maior e o teto mais alto, com boa evidência experimental em realidade virtual.

### Cited Findings
**Convenção documentada (imprensa de decoração; não é evidência)**
- A regra é descrita como: cor principal em cerca de 60% do ambiente, secundária em 30%, acento em 10%. Os textos dizem que é usada "for decades" sem citar autor, data ou publicação; os próprios designers a tratam como guia que pode ser quebrado. Leitura: só resumo de busca. Confiança: alta de que é convenção sem origem rastreável nestas fontes — [Homes & Gardens](https://homesandgardens.com/advice/60-30-10-rule); [Livingetc, "Is the 60-30-10 Rule Outdated?"](https://www.livingetc.com/us/advice/is-the-60-30-10-rule-outdated); [Apartment Therapy](https://www.apartmenttherapy.com/interior-design-rule-60-30-10-explained-37504313)

**Evidência sobre proporção de cor**
- Aksoy Özler, Hidayetoğlu & Yıldırım (2023), "Effect of Wall Colors and Usage Rates on The Perception of Interior Spaces", Gazi University Journal of Science 36(3):965–982: salas com cor quente, neutra ou fria em taxas de 10%, 50% e 100%. Ambientes com cor quente ou fria em 10% foram percebidos como mais espaçosos e bonitos que em 50% e 100%; mulheres e arquitetos de interiores preferiram ainda mais os ambientes com cor quente em taxa baixa. Leitura: só resumo de busca. Confiança: média-baixa (imagens simuladas, amostra turca, estatísticas não vistas) — [DergiPark, registro do artigo](https://dergipark.org.tr/en/pub/gujs/article/1120440)
- Fundos saturados são os menos preferidos e figuras saturadas as mais preferidas: apoio indireto a "grande área calma, pequena área viva". Confiança: alta no dado, média na transposição para ambientes — [PMC3037488](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488)
- Moon & Spencer incluíam "area balance" entre os elementos de ordem (áreas maiores para cores menos intensas); a proposta não foi validada por experimento. Confiança: média (secundária) — [tese PolyU](https://theses.lib.polyu.edu.hk/bitstream/200/3321/1/b21458911.pdf)

**Claridade das superfícies e tamanho percebido (grupo de Mainz, realidade virtual)**
- Oberfeld, Hecht & Gamer (2010), Quarterly Journal of Experimental Psychology: teto mais claro aumenta a altura percebida; o contraste de luminosidade entre teto e paredes não é o que determina a altura. Leitura: só resumo de busca. Confiança: média-alta (replicado pelo mesmo grupo) — [PDF do autor](https://www.staff.uni-mainz.de/oberfeld/downloads/oberfeld_hecht_gamer_2010.pdf)
- Oberfeld & Hecht (2011), "Fashion versus perception: the impact of surface lightness on the perceived dimensions of interior space", Human Factors: efeitos de teto e paredes aproximadamente aditivos; **a claridade do piso não teve efeito significativo na altura percebida**; o brilho total do ambiente não é o fator crítico. Leitura: só resumo de busca. Confiança: média-alta — [PubMed 21830513](https://pubmed.ncbi.nlm.nih.gov/21830513/)
- von Castell, Hecht & Oberfeld (2018), "Bright paint makes interior-space surfaces appear farther away", PLOS ONE: a extensão percebida de cada dimensão e a sensação de espaço aumentam quando a luminância das superfícies aumenta; trabalho do mesmo grupo relata largura crescendo com a luminância das paredes laterais e profundidade com a da parede do fundo. Leitura: só resumo de busca (página do PMC bloqueou o acesso automático). Confiança: média-alta — [PMC6124702](https://pmc.ncbi.nlm.nih.gov/articles/PMC6124702)
- Limite comum: ambientes simulados, não reais; todos do mesmo laboratório. O efeito do matiz do teto sobre a altura aparece só em trabalho preliminar (pôster) — [pôster, Univ. Mainz](https://experimental.psychologie.uni-mainz.de/files/2016/08/PosterCeilingColorECVP_web.pdf)

**Quente e frio em salas**
- Yildirim, Hidayetoglu & Capanoglu (2011), "Effects of interior colors on mood and preference: comparisons of two living rooms", Perceptual and Motor Skills 112(2):509–524: imagens digitais de duas salas imaginárias, só a cor mudando (quente, fria, acromática). Cores quentes renderam notas mais altas em "exciting" e "stimulating"; cores frias foram "not very arousing", mas tiveram nota mais alta em "spacious" e "restful". Mulheres avaliaram de forma mais positiva. Leitura: só resumo (abstract). Confiança: média (imagens, amostra turca) — [PubMed 21667759](https://pubmed.ncbi.nlm.nih.gov/21667759/)
- Estudo em lares de idosos (Torres, Serra, Llopis): a preferência entre quente e frio depende da atividade esperada no cômodo; em salas de atividade as cores quentes foram preferidas. Leitura: só resumo de busca. Confiança: baixa-média — [RiuNet UPV](https://riunet.upv.es/bitstream/10251/168616/1/Torres%3bSerra%3bLlops%20-%20Color%20preference%20cool%20versus%20warmn%20nursng%20homes%20depends%20on%20the%20expected%20actv....pdf)
- Estudo de dormitórios citado pelo buscador (DergiPark): ambientes com cores neutras foram em geral percebidos de forma mais positiva que os com cores quentes ou frias. Leitura: só resumo de busca; autor e ano não confirmados. Confiança: baixa — [DergiPark](https://dergipark.org.tr/en/pub/deparch/article/1505507)

### Inferences
- A forma defensável de apresentar o 60-30-10: "convenção de ofício, sem prova de que os números 60, 30 e 10 sejam os certos; o que tem algum apoio é a direção, isto é, cor forte em área pequena e base calma em área grande". O estudo de Özler aponta que, em paredes, o acento em torno de 10% supera 50%.
- "Neutros mais um acento" é o caso em que 60 + 30 são neutros. Combina com três achados: fundo saturado é o menos preferido, figura saturada é a mais preferida, e ambientes neutros foram bem avaliados. Para decoração solta em foto de imóvel, isso se traduz em um único matiz de acento repetido em duas ou três peças pequenas.
- "Limitar o número de matizes" e "igualar saturação e luminosidade dos coadjuvantes" não têm teste direto em interiores, mas saem da seção 1: matiz parecido e croma parecido aumentam a harmonia. Atenção: igualar a luminosidade entre duas cores de matiz diferente é o que os modelos penalizam; o que convém igualar é o croma, mantendo degraus de claro e escuro.
- "Equilíbrio quente/frio": a evidência não mostra um ponto de equilíbrio ideal. Mostra que frio lê como espaçoso e calmo, quente como estimulante, e que figura quente em fundo frio agrada. Para anúncio de temporada, base clara e neutra com acento quente pequeno é coerente com os dados; base quente saturada reduz a sensação de espaço.
- A edição não altera paredes nem móveis (regra do projeto), então os achados de Mainz servem para a luz e a exposição: clarear paredes e teto na revelação aumenta a sensação de espaço e de pé-direito; escurecer o piso não custa altura percebida. Tapete escuro não deve "baixar" o ambiente, segundo esses dados. Inferência minha, não testada em fotografia.

### Gaps
- Origem histórica do 60-30-10: não encontrada. Nenhum livro ou artigo datado foi localizado.
- Nenhum experimento encontrado que compare 60-30-10 com outras proporções (por exemplo 70-20-10 ou 80-15-5).
- Textos completos dos estudos de Mainz e dos estudos turcos não foram lidos; tamanhos de amostra e tamanhos de efeito ficam sem registro.
- Nada encontrado sobre paletas preferidas em anúncios de aluguel por temporada, nem sobre efeito de cor de decoração em reservas.

---

## 6. Como a cor ao redor muda a aparência de uma cor, e o que isso implica ao escolher um acento contra madeira, parede branca ou piso estampado?

### Takeaway
Cores vizinhas se empurram para longe uma da outra em matiz e em claridade: cada uma recebe um pouco do complementar da vizinha, e a clara parece mais clara ao lado da escura. A mesma almofada parece outra em cada fundo, então o acento tem de ser julgado no lugar onde ficará, não isolado.

### Cited Findings
- Chevreul, §16–17: cores contíguas parecem "as dissimilar as possible, both with regard to their optical composition and their depth of tone"; a cada uma soma-se o complementar da outra. Confiança: alta (texto original em tradução, lido direto) — [Project Gutenberg, eBook 76939](https://www.gutenberg.org/ebooks/76939)
- Vale também para claridade: dois cinzas lado a lado, o claro parece mais claro e o escuro mais escuro; o contraste simultâneo é mais intenso entre cores já complementares. Leitura: só resumo de busca. Confiança: média — [Colour Group (GB), "Chevreul's Law"](https://www.colour.org.uk/wp-content/uploads/2017/10/Chevreuls-Law-F1-web-good.pdf); [LibreTexts, "Understanding Simultaneous Contrast"](https://human.libretexts.org/Courses/Rio_Hondo_College/Color_Theory_and_Composition/07%3A_Color_Perception/7.02%3A_Understanding_Simultaneous_Contrast)
- Schloss & Palmer descrevem o mesmo mecanismo: o fundo induz na figura um desvio para o matiz complementar, de modo que um cinza sobre azul parece um pouco amarelado; propõem que isso explique por que a figura agrada mais sobre fundo de matiz contrastante. Confiança: alta — [PMC3037488](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488)
- Albers, "Interaction of Color" (1963): manual de estudo da percepção de cor que dá continuidade à teoria de Chevreul, com demonstrações em planos de cor chapada. Leitura: só resumo de busca; **o livro não foi aberto**. Confiança: baixa-média — [LibreTexts](https://human.libretexts.org/Courses/Rio_Hondo_College/Color_Theory_and_Composition/07%3A_Color_Perception/7.02%3A_Understanding_Simultaneous_Contrast)
- Estrutura do arranjo importa: em padrões centro-fundo a diferença de luminosidade é o fator mais importante da harmonia; em padrões lado a lado, a diferença de matiz. Confiança: média — [tese PolyU](https://theses.lib.polyu.edu.hk/bitstream/200/3321/1/b21458911.pdf)
- A fonte de luz altera a harmonia percebida de um conjunto. Confiança: alta — [Szabó, teses, 2011](https://konyvtar.uni-pannon.hu/doktori/2012/Szabo_Ferenc_theses_hu.pdf)

### Inferences
Todas as implicações abaixo são raciocínio meu a partir de Chevreul, Schloss & Palmer, Ou & Luo e Gao. Nenhuma foi testada em fotos de interiores.
- **Contra madeira (fundo laranja-amarelado, croma médio, luminosidade média):** a madeira empurra o objeto para o azulado. Cinza ou branco frio sobre madeira parecem mais azuis e frios do que são; bege e areia perdem cor e podem parecer acinzentados. Acentos da família da madeira (terracota, caramelo, mostarda clara) harmonizam por matiz parecido, mas precisam de degrau de luminosidade claro, senão somem. Azul ou verde-azulado dessaturado destaca (figura sobre fundo contrastante) e, de quebra, faz a madeira parecer mais quente. Vermelho saturado é a escolha de maior risco.
- **Contra parede branca:** o branco escurece e satura qualquer objeto por contraste de claridade; um tom médio parece mais escuro e mais vivo do que na amostra. Convém escolher o acento um pouco mais claro e menos saturado do que parece certo isolado. O branco da parede também revela o subtom dos outros brancos: lençol branco frio ao lado de parede branca quente faz a parede parecer amarelada (ver seção 3; sem experimento).
- **Contra piso ou azulejo estampado:** o padrão já contém vários matizes e alto contraste. Pela lógica aditiva dos pares, cada matiz novo cria um par de baixa harmonia com cada cor do padrão. O acento seguro é uma cor **tirada do próprio padrão** (matiz igual), em versão lisa, ou um neutro; peças novas sem estampa.
- **Regra de verificação:** julgar a cor do acento sempre na imagem final, no fundo final e depois do balanço de branco; uma cor aprovada sobre cinza ou em outra foto não transfere.
- O contraste simultâneo é mais forte em bordas diretas e áreas pequenas cercadas por área grande; uma manta sobre lençol branco muda menos do que um vaso pequeno contra um painel de madeira. Afirmação de base perceptiva geral, sem fonte específica nesta pesquisa.

### Gaps
- Não li Albers no original; não há página nem exercício citável. A frase atribuída a ele, de que uma cor pode parecer duas, não foi confirmada nas buscas.
- Fairchild, "Color Appearance Models": não consultado. Efeitos correlatos que conheço de memória e **não verifiquei** aqui: assimilação (efeito de Bezold, quando padrões finos puxam a cor para perto da vizinha em vez de afastar, relevante para estampas miúdas) e Helmholtz–Kohlrausch (cores saturadas parecem mais claras do que a luminância indica). Tratar como hipóteses a conferir.
- Nenhum estudo encontrado sobre escolha de acento decorativo contra madeira ou azulejo.

---

## Registro de fontes, leitura e buscas (24/12/2026)

**Grau de leitura por fonte**

| Fonte | Leitura | Observação |
|---|---|---|
| Schloss & Palmer 2011 (PMC3037488) | Parcial ampla | Introdução, 4 experimentos e fim da discussão; um trecho intermediário da discussão não lido |
| W3C WCAG 2.2 | Parcial dirigida | Critérios 1.4.1, 1.4.3, 1.4.6, 1.4.11 e três verbetes do glossário |
| Chevreul, trad. Spanton 1861 (Gutenberg 76939) | Parcial | Até §168; classificação das harmonias não lida |
| Tese de Gao (PolyU) | Parcial | Resumo, cap. 2 (revisão), trecho do cap. 4 |
| Szabó, teses de doutorado (2011) | Integral | Livreto curto em húngaro; sem resultados numéricos sobre direções |
| Patente US8427498B2 (Ou, Luo et al.) | Parcial | Equações com extração imperfeita; constantes a conferir |
| Ou & Luo 2006 (artigo) | Inacessível | Só resumo de busca |
| Szabó, Bodrogi & Schanda 2010 (artigo) | Inacessível | Só resumo de busca |
| Ou et al., modelo universal (2012?) | Só resumo de busca | Título e ano não confirmados |
| Birch 2012 | Só resumo | Abstract via buscador |
| Legge et al. 1990 | Só resumo de busca | |
| Oberfeld et al. 2010; Oberfeld & Hecht 2011; von Castell et al. 2018 | Só resumo de busca | PMC e repositório de Mainz bloquearam o acesso automático |
| Yildirim et al. 2011; Özler et al. 2023 | Só resumo | |
| Westland et al. 2007 | Só resumo de busca | |
| Imprensa de decoração (60-30-10) | Só resumo de busca | Convenção, não evidência |
| Itten, Munsell, Albers, Fairchild, Nemcsics | Não consultados | Só via fontes secundárias ou nada |

**Principais buscas feitas (24/12/2026)**
1. Ou Luo 2006 "A colour harmony model for two-colour combinations" equation CH = HC + HL + HH
2. Schloss Palmer 2011 "Aesthetic response to color combinations: preference, harmony, and similarity"
3. Szabó Bodrogi Schanda 2010 "Experimental modeling of colour harmony" Color Research Application
4. 60-30-10 rule interior design origin evidence
5. Ou Luo colour harmony model equations "equal-hue" "unequal lightness" principles
6. Oberfeld Hecht von Castell room color lightness perceived height spaciousness
7. Birch 2012 "Worldwide prevalence of red-green color deficiency"
8. Ou et al. "Universal models of colour emotion and colour harmony"
9. Szabó Bodrogi Schanda colour harmony results hue difference monochromatic complementary
10. equiluminant colors text illegible vibrating edges Livingstone Hubel luminance contrast legibility
11. Westland Laycock Cheung Henry Mahyar "Colour harmony" 2007 review Moon Spencer Itten criticism
12. Legge Parish Luebker Wurm 1990 "Psychophysics of reading XI"
13. interior color study living room warm cool arousal Yildirim 2011
14. Ozler Hidayetoglu Yildirim colour usage rate 10% 50% living space
15. Chevreul 1839 law of simultaneous contrast; Albers Interaction of Color

**Páginas que falharam:** zendy.io (conteúdo vazio), image-ppubs.uspto.gov (403), pmc.ncbi.nlm.nih.gov/articles/PMC6124702 (verificação de navegador), openscience.ub.uni-mainz.de (bloqueio anti-robô).
