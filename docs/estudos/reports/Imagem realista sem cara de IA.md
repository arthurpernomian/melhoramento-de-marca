Versão 1.0, de 26/12/2026.

# Como tratar fotos sem cara de IA

**O que é este arquivo.** Primeira versão de um estudo para ser enviado a um revisor independente. Segue o roteiro `docs/estudos/roteiro-pesquisador-profissional.md`, nas seis seções pedidas. Não altera nenhum padrão, regra ou arquivo do projeto. Tudo o que aparece como proposta depende de ordem do dono.

**Códigos.** **E01, E02…** remetem à tabela de evidências da seção 5.3. Os códigos são deste estudo; não são os mesmos do estudo de cores. **T0 a T12** (com um T3b) são os testes propostos na seção 4.5.

**Como ler as etiquetas.**
- **[Fato]** = resultado ou declaração documentada em fonte lida pela pesquisa.
- **[Observação própria]** = teste ou medição da própria empresa. Quase todos têm **uma amostra por condição**. Valem como indício, não como prova.
- **[Inferência]** = conclusão tirada de fatos, ainda não testada diretamente.
- **[Hipótese]** = suposição plausível sem dado.
- **[Convenção]** = prática de ofício de fotógrafos e editores, sem teste controlado encontrado.
- **[Não comprovado]** = afirmação popular ou de fabricante que nenhuma fonte lida demonstrou.

**Três perguntas em cada número.** O que foi contado? Em que país, ano e versão do modelo? Qual foi o resultado medido? **Nenhum número deste estudo serve como argumento de venda.** Eles vêm de outros países, de outros tipos de imagem ou de versões antigas dos modelos.

**Termos usados com sentido exato neste estudo.**
- **Fidelidade** = o que aparece na imagem tratada é o que existe na foto original e no lugar real: mesmos objetos, mesma quantidade, mesma forma, mesma cor de material, mesmo tamanho de cômodo.
- **Qualidade técnica** = exposição, cor, nitidez, ruído e enquadramento bem resolvidos.
- **Cara de IA** = impressão de quem olha de que a imagem foi feita ou refeita por máquina. É uma percepção. Não é o mesmo que "foi usada IA".
- **Preferência estética** = gosto. Uma imagem pode agradar e ser infiel, e o contrário.

---

## 1. Resposta principal

**1. O gerador em uso refaz a imagem inteira, e nenhum texto de pedido garante que os objetos fiquem iguais.** O fabricante do modelo diz isso por escrito: quando uma parte precisa ficar idêntica, a saída deve ser **composta sobre a foto original** (colar de volta os pixels originais), em vez de confiar no pedido (E13, E14). Um teste independente de novembro de 2026, com 4 fotos, descreve o mesmo modelo como algo que "reconstrói a foto em vez de editá-la" (E29). Os testes da empresa mostram o mesmo padrão: móveis grandes e câmera ficam, detalhes pequenos mudam (E04). *Confiança: alta para "o texto não garante"; média para a frequência do problema, que ninguém mediu.*

**2. Isso está em tensão com uma regra fixa da empresa.** A regra diz: "a foto real é a base; a IA não refaz a imagem inteira". No caminho atual (OpenArt, GPT Image 2.6, imagem-para-imagem), a foto real é a **referência**, e a imagem entregue é toda redesenhada. A regra não foi mudada por este estudo. A decisão é do dono (seção 3.11 e seção 6).

**3. O que faz um cômodo "parecer IA", pelo pouco que há medido, são quatro famílias de sinais:** textura lisa demais, cor deslocada, luz sem lógica e detalhe pequeno sem sentido (texto inventado, puxador fundido, azulejo fora do passo). Soma-se o "perfeito demais". Só um estudo lido incluiu interiores, misturados com paisagem e arquitetura (E33). *Confiança: média-baixa. A aplicação a quartos e cozinhas é inferência.*

**4. Ninguém pode prometer "nunca".** No mesmo estudo, cerca de 4 em cada 10 **fotos reais** foram marcadas como IA pelos participantes (conta derivada, a conferir no original; E33). Uma foto fiel, limpa e simétrica pode ser acusada de IA. O alvo realista é "foto profissional crível e fiel", conferida imagem por imagem.

**5. O texto do pedido ajuda em quatro pontos, e a empresa já usa os quatro:** inventário peça por peça do que fica igual, quantidade exata, lista fechada do que entra e luz descrita pela fonte que existe na foto. Fabricantes diferentes recomendam o mesmo (E12, E25), e os testes da empresa apontam na mesma direção (E04, E11). *Confiança: média. Os testes próprios têm uma amostra por condição.*

**6. Para ir além do texto há quatro caminhos, cada um com custo:** (a) colar de volta os pixels originais sobre a saída do gerador; (b) usar um modelo com máscara rígida, que trava pixels de verdade; (c) edição clássica, sem geração; (d) montar a decoração de verdade e fotografar de novo. O caminho (a) é o mais forte no papel e foi viável num teste **sintético** feito nesta pesquisa (E45). Não foi testado com uma saída real do gerador. Ele **mudaria o método aprovado** e por isso só existe como proposta (seção 4.2).

**7. A plataforma usada não oferece os controles que o fabricante recomenda para edição pontual.** O formulário do OpenArt para este modelo não tem máscara, marcação por círculo nem o ajuste de "complexidade" (E15, E16). O que se pode fazer hoje, sem mudar de ferramenta, é texto e conferência.

**8. A regra "uma imagem por pedido" tem um custo conhecido.** Todos os fabricantes lidos esperam que se gere mais de uma vez e se compare (E17). Com a regra mantida, é esperado que uma parte das imagens saia com defeito. A taxa é desconhecida. O procedimento coerente com a regra é o que a empresa já faz: mandar a imagem, lado a lado com a original, e dizer o defeito.

**9. A decoração solta inserida por edição é o ponto mais sensível diante das regras de anúncio.** Regras de serviços de anúncio dos EUA tratam isso como "imagem alterada digitalmente", com aviso e foto original ao lado (E43). A regra do Airbnb lida é de resultado: a foto tem de representar o espaço com precisão (E41). A proposta "o anfitrião precisa ter os objetos antes de publicar" segue sem decisão do dono.

**10. O que este estudo propõe de prático** está na seção 4: uma lista de 24 sinais para inspecionar, um quadro das opções de preservação, um modelo de pedido comentado em inglês americano, uma rotina de conferência para uma única imagem e catorze testes. **Tudo o que é modelo de pedido e teste está marcado como proposta não testada.**

---

## 2. Objetivo e escopo

**Pergunta central.** Como tratar, com um modelo de imagem por IA, fotos amadoras de celular (quartos de aluguel para o Airbnb, pratos para o iFood), de modo que o resultado pareça natural, realista e feito por fotógrafo profissional com câmera, sem cara de IA, preservando os objetos originais; e como montar o pedido (prompt) para isso?

**Quem usa.** O dono da empresa, que não é especialista em imagem nem em programação, e o assistente que monta os pedidos. Depois, um revisor independente.

**Perguntas menores.**

| Nº | Pergunta | Evidência adequada | O que mudaria a conclusão |
|---|---|---|---|
| P1 | Que sinais fazem uma imagem parecer IA ou tratada demais? | Estudos com pessoas; guias forenses; prática de ofício | Um estudo só com interiores editados a partir de foto real |
| P2 | O gerador em uso preserva os objetos? | Documentação do fabricante; testes independentes; testes da empresa | Uma medição do GPT Image 2.6 mostrando preservação alta em cômodos |
| P3 | O que o texto do pedido consegue e o que não consegue? | Guias dos fabricantes; estudos controlados; testes da empresa | Teste com várias amostras por condição |
| P4 | Que opções existem além do texto? | Documentação de ferramentas; testes de viabilidade | Teste com par real (original e saída) |
| P5 | Como conferir uma única saída? | Métodos de avaliação publicados; erros já vistos | Protocolo validado com taxa de acerto |
| P6 | Onde a evidência bate nas regras da empresa e das plataformas? | Regras escritas; decisões registradas | Texto oficial diferente do que foi lido |

**Critérios de sucesso, em termos observáveis.**
- "Preservar os objetos" = na comparação lado a lado, cada item da lista de fixos tem a mesma quantidade, forma, cor e posição.
- "Parecer foto profissional" = nenhum dos sinais da lista da seção 4.1 aparece em miniatura, em tela cheia e com ampliação.
- "Sem cara de IA" = uma pessoa de fora, sem saber do tratamento, não aponta a imagem como feita por máquina. **Este critério nunca foi testado na empresa:** até hoje o único juiz foi o dono (E09).

**O que fica fora.**
- Correção de distorção de lente e de perspectiva antes de gerar. **Foi recusada pelo dono em 24/12/2026 e está fora do método.** Aparece aqui só como fato registrado (E10).
- Posição e enquadramento de câmera (há outro estudo encomendado).
- Cor, emoção e luz do ambiente. Estão em [Cores luz e emoções v2](Cores%20luz%20e%20emo%C3%A7%C3%B5es%20v2.md). Este estudo só usa de lá o que trata de naturalidade, balanço de branco e conferência antes de publicar.
- Rosto de pessoa. A regra da empresa já proíbe refazer rosto; os pedidos pedem imagem sem pessoas.
- Parecer jurídico. Onde aparece lei, é pergunta para advogado.

**Regras fixas respeitadas neste estudo** (E01): toda geração parte da foto original, nunca de imagem de IA; a IA não refaz a imagem inteira nem rosto; preservar características fixas e objetos originais; só entra decoração solta (manta, almofada, roupa de cama, tapete, vaso simples, livro), sem flor; nenhuma imagem de cliente leva texto; pedidos em inglês americano; uma imagem por pedido, sem gerar de novo para corrigir; comparações lado a lado; correção de distorção fora do método; método em uso é o Padrão 02, e padrão aprovado não se edita; sempre a verdade.

---

## 3. Estudo

### 3.1 Três coisas diferentes que costumam ser misturadas

**[Inferência]** Uma imagem pode falhar de três modos, e cada um se confere de um jeito:

| Falha | Exemplo | Como se confere |
|---|---|---|
| De fidelidade | Terceiro banquinho; pé cilíndrico que virou quadrado | Contra a foto original, item por item |
| De aparência (cara de IA ou de tratamento exagerado) | Madeira lisa como plástico; luz igual em tudo | Olhando só a imagem final, de longe e de perto |
| De qualidade técnica | Dominante azul; foto escura; inclinada | Olhando a imagem final e medindo |

O método do projeto já registra a regra de ouro entre as duas primeiras: "Uma nota estética nunca compensa uma falha de fidelidade" (método Verti v2, `docs/metodo-verti/metodo-v2.md:194-200`).

### 3.2 O que as pessoas notam quando desconfiam de IA

**O que foi medido com pessoas.**

**[Fato]** Num estudo dos EUA (Northwestern, 2024–2025), 50.444 participantes deram 749.828 respostas sobre imagens de **pessoas**, feitas com modelos de 2023 e 2024. O resultado medido foi acerto em dizer "IA" ou "real": 76% nas imagens de IA e 74% nas fotos reais. Com 1 segundo de exposição o acerto ficou perto de 72%; com mais tempo, subiu ([Kamali et al. 2025](https://arxiv.org/html/2502.11989v1); E32). Os números foram lidos por ferramenta de extração e merecem conferência no original.

**[Fato]** Num estudo alemão (104 adultos, pesquisa em abril de 2025), com 50 imagens por pessoa de **paisagens, arquitetura e interiores**, o acerto geral foi 63,7%. Por modelo gerador, foi de 86,73% a 29,04%. O modelo mais difícil (FLUX.1-dev) enganou a maioria ([Högemann et al. 2025](https://www.frontiersin.org/articles/10.3389/frai.2025.1707336/full); E33). São 5 imagens por modelo, e o estudo não separa o acerto só de interiores.

**[Fato]** No mesmo estudo, as pistas que os participantes escreveram foram contadas: textura (108 menções), plantas (82), luz e sombras (59), elementos de interior (50), cor (48), linhas (42), desfoque (28), distorção (26), reflexos (21). Sobre o modelo mais convincente, vários comentários foram do tipo "arrumado demais" (E33). **Limite:** pista relatada não é pista que acerta. O estudo não cruza uma coisa com a outra.

**[Fato, com conta derivada]** As fotos reais tiveram em média 14,78 acertos em 25. Isso dá cerca de 59% de acerto, ou seja, cerca de 41% das fotos reais foram marcadas como IA. O artigo não enuncia esse percentual; a conta é 14,78 ÷ 25 (E33).

**Como os sinais são classificados.**

**[Fato]** Um guia dos mesmos autores do primeiro estudo organiza os sinais em cinco categorias. Três valem para cômodos e objetos ([Kamali et al. 2024](https://arxiv.org/pdf/2406.08651); E34):
- **Estilo:** textura de plástico ou cera; aparência "de cinema"; um ponto com detalhe exagerado; partes com nitidez ou cor diferentes do resto.
- **Função:** objeto flutuando ou fundido com outro; objeto que não funcionaria; defeito que aparece ao ampliar; texto e logotipo com letras inventadas.
- **Física:** sombras em direções incompatíveis; reflexo que não corresponde à cena; linhas retas que entortam.

**[Fato]** O próprio guia faz duas ressalvas. Primeira: fotos profissionais reais também são feitas para parecer limpas e "de cinema", então esses traços sozinhos não provam IA. Segunda: sinais visíveis **nem sempre existem** numa imagem de IA (E34).

**O olho e a física.**

**[Fato]** Em 2023, classificadores que só olhavam geometria (linhas, perspectiva, relação objeto–sombra) separaram fotos reais de imagens geradas em interiores (quartos, cozinhas, salas), com modelos daquele ano ([Sarkar et al. 2024](https://arxiv.org/abs/2311.17138); E35). **[Fato, visto só em trecho de busca]** Já as pessoas percebem erro gritante de sombra e reflexo, e ficam pouco acima do acaso com erro sutil ([Nightingale et al. 2019](https://link.springer.com/article/10.3758/s13414-019-01773-w); E35). **[Inferência]** Erro físico grosseiro derruba a imagem. Erro sutil passa para a maioria e só aparece com régua.

**[Hipótese]** Quando a foto real é a base, a geometria e as sombras originais servem de âncora. O risco se concentra onde o modelo cria ou move algo: objeto novo sem sombra de contato, sombra em direção diferente das outras, objeto novo sem reflexo em piso ou azulejo brilhante.

**Comida.**

**[Fato]** Num estudo do Reino Unido com imagens de comida recriadas no DALL-E 3 (modelo de 2023), participantes disseram identificar a IA procurando o que parecia "perfeito demais". Os autores observaram, sem medir cor, que as imagens de IA pareciam mais brilhantes, com luz mais quente e uniforme, e em um exemplo com porção mais farta que a original. O resultado medido foi "quão apetitoso parece", numa escala de 1 a 9, com 297 pessoas: sem aviso, a imagem de IA foi julgada mais apetitosa; avisar que a foto era real aumentou o apelo, e avisar que era de IA reduziu a vantagem ([Califano e Spence 2024](https://ora.ox.ac.uk/objects/uuid:59273469-958a-4461-9909-a66232417390); E38). **Limites:** um país, um modelo antigo, medida de opinião e não de pedido feito.

**[Inferência]** O prejuízo aparece quando o público percebe ou é informado de que a imagem é de IA. Por isso "não parecer IA" tem valor em comida. Em hospedagem, é hipótese por analogia.

### 3.3 "Tratada demais" e "cara de IA" dividem vários sinais

**[Fato]** Num teste de 2007 com 14 métodos de mapeamento de tons (a técnica que tenta mostrar detalhe nas sombras e nas áreas claras ao mesmo tempo), 20 observadores e 3 cenas, os autores concluíram que reproduzir bem os atributos gerais da imagem (contraste geral, brilho geral, cores) pesa mais para a percepção natural do que os detalhes locais. O mesmo artigo define o halo: uma faixa clara ou escura em volta de uma borda de alto contraste ([Čadík et al. 2008](https://www.cg.tuwien.ac.at/research/publications/2008/CADIK-2008-EHD/CADIK-2008-EHD-Preprint.pdf); E36). O estudo de cores traz os coeficientes desse teste e o cuidado de leitura: eles não são parcelas percentuais ([Cores v2, seção 3.6](Cores%20luz%20e%20emo%C3%A7%C3%B5es%20v2.md)).

**[Convenção]** Um fotógrafo de imóveis lista cinco erros que fazem a foto parecer falsa. O mais grave é a vista da janela mal recuperada, que fica "pintada". Outro é levantar as sombras na edição ([Fstoppers, 17/6/2026](https://fstoppers.com/education/real-estate-photos-look-fake-five-mistakes-quietly-ruining-your-work-903062); E37). É a opinião de um profissional, sem medição.

**[Observação própria]** O dono reprovou a cozinha da rodada 7 por "aspecto de falso" e disse não saber apontar a causa. O assistente escreveu seis causas possíveis (luz igual em tudo, reflexos apagados, janela de noite virando dia, madeira alaranjada, nitidez demais, duas passagens pela IA). O próprio arquivo chama isso de "diagnóstico visual, não medido". As seis foram trocadas de uma vez na rodada 8, que foi aprovada. Não dá para dizer qual delas resolveu (E09).

**[Observação própria]** Antes disso, medições das referências aprovadas pelo dono contra os testes reprovados apontaram "claridade sem sombra" como o erro dos reprovados. A amostra era pequena e com recortes escolhidos à mão (`docs/estudo-fotografia.md:15-23`).

**[Hipótese]** Parte do que se chama de cara de IA em imóveis é cara de HDR exagerado: luz uniforme, sombras levantadas, cor viva demais. As duas coisas pedem o mesmo remédio: manter de onde vem a luz, manter cantos mais escuros, cor contida. Para a parte de luz, balanço de branco e vivacidade, valem as recomendações R1, R3 e R4 do estudo de cores ([Cores v2, seção 4.6](Cores%20luz%20e%20emo%C3%A7%C3%B5es%20v2.md)).

### 3.4 O que uma câmera real deixa na foto, e o que o celular já tirou

**[Fato]** O celular tem abertura pequena e fixa, e por isso quase não desfoca o fundo. Ele reduz ruído e reforça nitidez por conta própria; redução forte de ruído borra texturas finas. O desfoque artificial "só sugere" o efeito e ignora profundidades ([Delbracio et al. 2021, Google Research](https://ar5iv.labs.arxiv.org/html/2102.09000); E39).

**[Hipótese]** A foto de celular que chega para tratamento já vem meio alisada. O gerador soma uma segunda camada de alisamento. O sinal mais provável é **perda de textura fina** em madeira, tecido, parede e rejunte, e não a falta de granulação em si.

**[Não comprovado]** Três ideias populares ficaram sem fonte que as sustente: "foto real sempre tem granulação visível", "aberração cromática prova câmera" e "pôr grão de filme deixa mais real". O ruído real depende do brilho de cada área; um grão igual em tudo não o reproduz. Nenhum estudo lido mostra que o público percebe a diferença.

**[Convenção, sem fonte aberta]** Em fotografia profissional de interiores usa-se tudo em foco. Se for assim, nitidez em todo o quadro não é sinal de IA. Sinal é desfoque sem lógica: fundo desfocado em cômodo pequeno, ou um objeto fora de foco ao lado de outro nítido no mesmo plano.

### 3.5 O gerador em uso reconstrói a imagem inteira

**O que está em uso** (E02). **[Observação própria]** OpenArt, modelo GPT Image 2.6 Sunburst, modo imagem-para-imagem (o modelo recebe uma foto e um texto e devolve outra imagem), só a foto original como referência, 2k, qualidade média, uma imagem. As saídas registradas tiveram 1792 × 1344 e 1344 × 1792 pixels.

**O que o fabricante declara.**

**[Fato]** O guia da OpenAI para este modelo diz: se uma parte da imagem precisa ficar idêntica pixel a pixel, componha a edição aprovada sobre a original ([OpenAI, guia de pedidos do GPT-Image-2.6](https://developers.openai.com/api/docs/guides/image-prompting); E13). "Compor" aqui é montar a imagem final em camadas, usando os pixels originais onde nada deveria mudar.

**[Fato]** Sobre máscara (um arquivo que marca a área a editar): no GPT Image ela "é inteiramente baseada no pedido"; o modelo a usa como orientação e pode não seguir a forma com precisão. Em edições em vários turnos, "detalhes ainda podem mudar". Limitações declaradas: texto pequeno, consistência de elementos de marca, controle de composição ([OpenAI, guia de geração de imagem](https://developers.openai.com/api/docs/guides/image-generation); E14, E18).

**[Fato]** O modelo 2.6 tem um parâmetro chamado `complexity`. O padrão é `high`. Para edição pontual, o guia manda começar com `low`, porque complexidade alta pode "introduzir mudanças indesejadas" (E15).

**[Fato]** A OpenAI afirmou, no lançamento da versão 2.5 (8/9/2026), que o modelo ficou "melhor em editar só o que foi pedido" ([OpenAI](https://openai.com/index/introducing-chatgpt-images-2-5/)). É alegação de fabricante, sem número.

**O que a plataforma oferece.**

**[Fato, leitura direta do formulário em 26/12/2026]** Para este modelo em imagem-para-imagem, o OpenArt expõe: texto, número de imagens (1 a 8), proporção (lista fixa, padrão 4:3), resolução (1k, 2k, 4k), qualidade (só baixa, média, alta), formato, até 16 referências e reescrita automática do pedido (desligada por padrão). **Não há** campo de máscara, de marcação por círculo, de `complexity` nem de fidelidade à entrada (E16). **[Hipótese]** O mais provável é que o pedido rode com `complexity` no padrão `high`. Não há como confirmar o valor que o OpenArt envia.

**[Fato]** O blog do OpenArt diz que a edição por círculo existe em **outra ferramenta** da plataforma, o Image Editor ([OpenArt, 12/12/2026](https://openart.ai/blog/gpt-image-2-6-prompt-guide/)). A pesquisa não verificou se ela aceita a foto original em 2k.

**O que testes de fora mostram.**

**[Fato]** Um teste de um avaliador, com 4 fotos reais, no GPT-Image-2.6 Sunburst pela API (7/11/2026): na remoção de um objeto, o quadro inteiro foi regenerado; uma anotação à mão "Fresh Mail" virou "Fresh Hall"; um prendedor de papel mudou de forma; a pele voltou um pouco mais lisa e quente. Frases do autor: o modelo "ainda reconstrói a sua foto em vez de editá-la"; "texto que você especifica é confiável, texto que o modelo preenche não é" ([PhotoWorkout](https://www.photoworkout.com/?p=223762); E29). Nesse teste as saídas tiveram cerca de 1536 × 1024; no OpenArt, a empresa obteve imagens maiores (E02).

**[Fato]** Uma medição acadêmica de 2025 sobre o **GPT-Image-1** (versão antiga, desligada em 23/10/2026), com 1.080 pares de edição: foi o modelo que mais obedeceu à instrução (85,00%) e um dos que menos preservaram as áreas que deviam ficar iguais. Nessas áreas, o SSIM (índice de 0 a 1 que compara a estrutura local de duas imagens; 1 = iguais) foi 0,5704, contra 0,9585 do melhor modelo. Os autores escrevem que ele "frequentemente introduz mudanças não pedidas" ([GIE-Bench, Apple](https://arxiv.org/html/2505.11493v3); E28). **Limite:** não há medição publicada para o 2.6.

**[Inferência]** As três fontes (fabricante, avaliador, medição antiga) e os testes da empresa apontam na mesma direção: neste caminho, a deriva de detalhes pequenos é comportamento normal, não acidente raro. A conferência de objetos precisa ser feita em toda imagem.

### 3.6 O que os testes da empresa mostraram

Tudo nesta subseção é **[Observação própria]**, de 23 e 24/12/2026, quase sempre com uma amostra por condição. Os próprios arquivos do projeto chamam esses resultados de "indício".

**O que o gerador segura e o que ele troca** (E04). Câmera, móveis grandes e paredes ficaram. Na rodada 5, o desvio mediano de posição entre base e saída foi de 0,8 a 1,4 pixel. Os defeitos apareceram em detalhes pequenos e repetitivos:

| Família | Defeitos registrados |
|---|---|
| Contagem | Terceiro banquinho |
| Peças pequenas | Três botões inventados no forno; alavanca inventada na fechadura; faixa de comando do forno sumida; pés cilíndricos do guarda-roupa saindo quadrados |
| Padrões repetidos | Emendas novas nos azulejos; painel liso da janela saindo canelado; ripado do pé da mesa apagado |
| Texto | Marca do forno com letras inventadas (ilegível na original; o dono mandou deixar) |
| Objeto inventado ou alterado | Manta e colcha inventadas (rodada 5, outro pedido); franja na manta |
| Prumo | Guarda-roupa inclinado |
| Luz | Janela de noite virando dia; sol no braço do sofá sumido |
| Resto de remoção | Sobra escura da lixeira atrás dos bancos |
| Cor | Madeira mais saturada e piso mais amarelo na cozinha final; lençol levemente lilás perto da janela |

**O que funcionou no texto.** O registro diz: "dizer a quantidade exata ('exactly two stools, never three') e descrever azulejo, janela e pé da mesa um por um" (`docs/geradores.md:39`). A luz noturna foi mantida depois que o texto passou a descrever a luz que já existia e a dizer "Do not turn it into daylight".

**O que o texto não resolveu sozinho** (E05). Em dois casos, a correção por texto consertou o alvo e outro defeito apareceu: a correção dos bancos veio com emendas nos azulejos e janela canelada; a versão final da cozinha saiu com cor mais viva que a versão "com bug", e o dono achou a "com bug", tirando o defeito, "um pouco melhor". Com uma amostra por pedido, não se separa efeito do texto novo de variação entre gerações.

**O campo de realismo** (E06). O Padrão 02 acrescentou ao pedido um campo de cerca de 200 a 260 palavras sobre fonte de luz, sombras, reflexos por material, peso, forma e superfície, tirado dos 45 critérios fornecidos pelo dono. O registro do teste: "Ganho mais claro: a manta, com peso e dobras desiguais. Luz e reflexos mudaram pouco." Uma amostra.

**Dois caminhos reprovados pelo dono.** Tratar a foto só por cálculo, sem IA (rodada 4): "está horrivel. parece uma foto amadora." (E08). Passar uma imagem de IA de novo pela IA: proibido desde 24/12/2026 (E01).

**Luz "estourada".** O dono preferiu o OpenArt por achar a luz menos "vibrante" e "estourada". A medição registrada, com duas fotos, achou diferença de 2 a 3 pontos de claridade nos brancos e madeira mais fria no ChatGPT, e **nenhum branco estourado de fato** em nenhuma versão (E07). A impressão do dono e a medição não dizem a mesma coisa; as duas ficam registradas.

**O que nunca foi testado.** Variação entre gerações com o mesmo texto e a mesma foto; efeito isolado do campo de realismo; efeito do tamanho do pedido; português contra inglês com várias amostras; qualidade alta contra média; avaliação por pessoas de fora.

### 3.7 O que as palavras do pedido fazem, segundo quem fabrica os modelos

**Onde os fabricantes concordam.**

**[Fato]** OpenAI, Google, Black Forest Labs (BFL, fabricante do FLUX) e BytePlus (Seedream) recomendam o mesmo núcleo para edição: dizer a mudança com verbo preciso, dizer o que fica igual e nomear cada elemento pelo que ele é, sem "isso" ou "aquilo". A OpenAI escreve: diga "change only X" e liste os detalhes a preservar. A BFL escreve que a lista de preservação deve nomear "cada elemento importante da cena, não só 'o resto da imagem'". O Google manda descrever "em grande detalhe" o que é crítico (E12, E25). **[Inferência]** O inventário peça por peça do Padrão 02 é a prática mais apoiada de todas.

**[Fato]** Para parecer foto real, a OpenAI recomenda pedir "real photograph" de forma explícita e, em exemplos, excluir "cinematic lighting, dramatic color grading" e "heavy retouching". Diz ainda que especificações de câmera são "pistas de aparência", não simulação física (E24). Esses exemplos são de imagens com pessoas e de geração do zero.

**[Fato]** Palavras de clima e de qualidade são tratadas como vagas ou inúteis. O blog do OpenArt: uma palavra como "luxury" obriga o modelo a adivinhar; troque por duas ou três coisas que a câmera registraria. A BFL: etiquetas como "masterpiece" e "highly detailed" acrescentam pouco (E23). **[Não comprovado]** Nenhuma fonte lida prova que essas palavras **causam** cara de IA. Os próprios fabricantes usam "premium", "cinematic" e "ultra-realistic" quando querem visual de anúncio.

**Onde divergem.**

**[Fato]** Negativas. BFL e Google mandam trocar "no X" por descrição positiva ("an empty promenade" em vez de "no crowds"). A OpenAI faz o oposto: usa e recomenda listas de exclusão ("no extra text", "do not add new elements") (E20). Um estudo de novembro de 2026 sobre geração do zero mediu que os modelos suprimem mal o que foi negado; o conceito negado apareceu mesmo assim em parte dos casos. Só o resumo foi lido, e o estudo não trata de edição ([T2I-NSI](https://arxiv.org/abs/2611.09304); E20). **[Inferência]** Como o modelo em uso é da OpenAI, as negativas do Padrão 02 não contrariam o fabricante. A precaução apoiada pelos outros dois é escrever o estado positivo junto. O Padrão 02 já faz isso em parte ("The countertop and the table stay empty").

**[Fato]** Ordem. O blog do OpenArt recomenda "escreva a mudança primeiro, depois uma lista curta do que manter". A OpenAI não fixa ordem entre mudança e preservação. A BFL diz: "ponha primeiro o que mais importa" (E27). O Padrão 02 põe a lista de preservação primeiro. **[Não comprovado]** Não foi encontrado teste controlado de ordem.

**Tamanho do pedido.**

**[Fato]** Nenhum guia oficial lido diz que pedido longo "dilui" a instrução nos modelos de 2026. O que dizem: "específico, não necessariamente longo"; "remova toda frase que não descreve algo visível" (BFL); conciso e preciso é melhor do que empilhar vocabulário (Seedream) (E21).

**[Fato]** Um estudo de 2025 com modelos daquele ano (não inclui o GPT Image 2.x) mediu que **mais operações de edição no mesmo pedido** pioram a preservação e a estética, e que as saídas ficam com aparência mais sintética conforme a instrução fica mais complexa ([Complex-Edit](https://arxiv.org/abs/2504.13143); E21).

**[Observação própria]** O pedido da cozinha simples tem 726 palavras e 19 negações; o do quarto simples, 576 palavras. Um pedido reúne várias operações: tirar objetos, mover bancos, acrescentar roupa de cama, corrigir a cor da luz, corrigir a inclinação (E03).

**[Inferência]** O risco apoiado por evidência não é o número de palavras. É o **número de operações simultâneas**. Uma lista longa de preservação não é o mesmo caso que oito mudanças.

**Uma mudança por vez ou tudo de uma vez.**

**[Fato]** OpenAI, Google, BFL e OpenArt recomendam uma mudança por pedido e conferir a cada passo (E17). **[Fato]** O único estudo controlado lido achou o contrário para a qualidade final: executar em sequência degradou mais do que executar a instrução composta de uma vez. A BFL admite artefatos visíveis depois de seis edições em cadeia. O mesmo estudo achou que gerar várias e escolher a melhor melhora o resultado (E22).

**[Inferência]** Para a empresa, que não pode usar imagem de IA como entrada, o pedido único é coerente com o estudo controlado. O conselho "uma mudança por vez" dos fabricantes serve mais para diagnosticar do que para obter a melhor imagem final.

**Três observações sobre o texto atual, sem julgamento de mérito.**

**[Inferência]** O bloco fixo final "Realism" repete, de forma genérica, parte do que o campo de realismo já diz de modo específico. O efeito dessa repetição não foi testado.

**[Hipótese]** O campo de realismo pede "very fine, even grain". Em edição, pedir grão é pedir que o modelo **acrescente** algo sobre a foto real. Pedir para **preservar** as irregularidades que a foto já tem (o que o bloco fixo faz) é mais coerente com as fontes. Nenhum guia testa esse efeito em edição.

**[Hipótese]** Os 45 critérios vêm, em boa parte, de fontes de computação gráfica. Se vocabulário de renderização no pedido puxa o resultado para aparência de render, ninguém testou.

### 3.8 Além do texto: quem trava pixels de verdade

**[Fato]** Em 2026 há dois tipos de máscara. A que só orienta (OpenAI). E a que trava pixels: FLUX 3.1 com máscara pintada (preto fica "travado, idêntico pixel a pixel" à imagem de entrada), Gemini Nano Banana 3 com máscara rígida, FLUX.1 Fill e a seleção do preenchimento generativo da Adobe ([BFL](https://docs.bfl.ml/flux_3_1/flux31_image_edit.md); [Google](https://aistudio.google.com/docs/image-generation); E19). A BFL avisa: deixe margem na máscara para sombras e reflexos do objeto novo. A pesquisa não verificou se o OpenArt oferece esses modelos com máscara.

**[Fato]** A documentação de uma biblioteca aberta de difusão descreve a técnica de "sobrepor" a original fora da máscara para forçá-la a ficar igual, "à custa de transições menos naturais", e de suavizar a borda da máscara para disfarçar a emenda ([Diffusers](https://huggingface.co/docs/diffusers/using-diffusers/inpaint); E31).

**[Fato, só resumo lido]** Um trabalho de 2026 (ainda pré-publicação) testou imagens com uma parte refeita por IA. Com 153 participantes, o acerto em identificar a edição caiu de 63,8% para 56,2% quando o fundo original foi recolocado sobre a imagem editada ([Nebioglu et al.](https://arxiv.org/abs/2602.00192); E30). **[Inferência]** Manter os pixels reais no que não precisava mudar ajuda nas duas frentes: fidelidade e aparência. A arquitetura estudada não é necessariamente a do GPT Image.

**Edição clássica.** **[Fato]** Regras de serviços de anúncio de imóveis dos EUA tratam luz, cor, balanço de branco, nitidez, corte e endireitamento como ajuste comum, sem aviso, desde que não mudem como o imóvel é representado (E43). **[Inferência]** Com uma única foto de celular em JPEG, a edição clássica fica limitada a exposição, curvas, balanço de branco, ajustes por área, ruído e nitidez. Janela estourada sem informação não se recupera sem inventar. **[Observação própria]** A única tentativa da empresa nesse caminho, na rodada 4, foi reprovada pelo dono (E08). Aquela tentativa tratou a foto inteira por cálculo. Ela não testou o caminho híbrido descrito abaixo.

**Teste de viabilidade do caminho híbrido.** **[Observação própria, teste sintético, uma imagem]** Em 26/12/2026 a pesquisa simulou uma "saída de IA" por cálculo sobre uma imagem fictícia do repositório (deslocamento de 7 a 9 pixels nos cantos, desfoque, imagem mais clara e quente, um objeto alterado e um objeto novo). Depois: alinhou a saída à original por pontos correspondentes e levou para a original só a diferença de luz e cor "de baixa frequência" (as variações largas e suaves, sem o detalhe fino). Resultado: o detalhe fino do híbrido ficou com SSIM 0,998 em relação à original, contra 0,869 da saída alinhada; a luz e a cor do híbrido ficaram próximas das da saída (E45). **Limites:** uma imagem; deformação artificial e igual no quadro todo; **saída real do gerador não foi testada**, porque as fotos de cliente ficam fora do repositório.

**[Inferência]** O limite do híbrido é a geometria. Alinhamento geral corrige deslocamento e leve mudança de câmera. Não corrige um pé de móvel redesenhado: ali a luz transferida forma halo ou sombra fantasma. Há também uma escolha delicada no "raio" da transferência: raio pequeno traz textura inventada junto; raio grande perde sombras de contato e reflexos novos, que são o ganho de realismo do Padrão 02.

### 3.9 Como se mede fidelidade, e por que nenhuma medida aprova sozinha

**[Fato]** Os testes acadêmicos medem preservação **só na região que devia ficar igual**, depois de alinhar as duas imagens (E28, E47). **[Fato]** Não foi encontrado nenhum limite publicado do tipo "acima de X, os objetos foram preservados" (E47).

**[Fato]** As medidas de pixel (PSNR, SSIM) são "rasas": perdem nuances de percepção e até premiam borrão. Um artigo de 2026 sobre ampliadores generativos mostra que eles podem trocar um texto por outro ou alterar um rosto sem que essas medidas acusem ([Hallucination Score](https://arxiv.org/html/2507.14367v2); E47).

**[Inferência]** Como o método da empresa muda a luz de propósito, as medidas de pixel caem mesmo quando os objetos estão intactos. O uso útil de qualquer medida é **apontar onde ampliar**.

**[Observação própria, mesmo teste sintético]** Um mapa automático de diferenças de bordas achou o objeto alterado, **não** achou o objeto novo liso e deu 3 falsos alarmes entre os 5 piores blocos (E46). Mapa automático orienta o olho. Não aprova nem reprova.

**[Fato]** O método de avaliação que a OpenAI publica manda usar verificações separadas para "a mudança pedida foi feita" e "o resto ficou igual", sem tirar média entre as duas, e lembra que um recorte ampliado ajuda o revisor humano a pegar um botão trocado que some em tela cheia ([OpenAI Cookbook](https://developers.openai.com/cookbook/examples/multimodal/image_evals.md); E26).

### 3.10 Regras de anúncio e sinais de procedência

**Airbnb.** **[Fato]** As regras básicas para anfitriões, seção de precisão do anúncio, exigem que fotos e descrição representem com precisão o espaço oferecido e mandam remover conteúdo alterado digitalmente de forma enganosa. A página foi aberta em parte nesta pesquisa ([Airbnb, artigo 2895](https://www.airbnb.com/help/article/2895); E41). O parecer de revisão do estudo de cores cita a versão brasileira com redação mais detalhada: remoção se IA ou outra tecnologia tiver sido usada para "editar falhas, ocultar danos, adicionar comodidades ou atributos que não façam parte de uma acomodação". **Esta pesquisa não conferiu essa redação literal**; ela é citada como o parecer a traz.

**iFood.** **[Fato, conferido pelo estudo de cores, não por esta pesquisa]** O comunicado público de 29/01/2026 permite imagem gerada ou aprimorada por IA desde que represente de forma fiel o produto e que fique claramente sinalizado o caráter ilustrativo (E42). O detalhe e as pendências estão em [Cores v2, seção 4.9](Cores%20luz%20e%20emo%C3%A7%C3%B5es%20v2.md). Nesta pesquisa, a única reportagem buscada deu erro de acesso.

**Padrão do setor nos EUA (referência, não regra brasileira).** **[Fato]** Três serviços de anúncio de imóveis (Califórnia, Arizona, Carolina do Norte) separam "ajuste comum" de "imagem alterada digitalmente". Acrescentar, remover ou trocar móveis e eletrodomésticos é alteração. No Arizona, **arrumar bagunça por software** também conta. Na Carolina do Norte, é proibido esconder defeito e mudar dimensões; decoração virtual com bens pessoais é permitida com aviso sobre a imagem. Em todos, a foto original aparece logo antes ou depois da alterada ([CRMLS](https://kb.crmls.org/knowledgebase/digitally-altered-images-faqs/); [ARMLS](https://armls.com/digitally-altered-media); [Canopy MLS](https://support.canopymls.com/kb/article/104-digital-images-virtual-staging-and-unauthorized-use-of-listing-content); E43).

**[Inferência]** Por essas definições, a versão "completa" da empresa (manta, almofada, vaso, tapete inseridos) seria imagem alterada: permitida, com aviso e original ao lado. A versão "simples" com arrumação por edição ficaria na fronteira (conta como alteração no Arizona). Só luz e cor ficam do lado do ajuste comum.

**Procedência.** **[Fato]** A OpenAI declara que imagens geradas por seus modelos levam um metadado de origem (C2PA) e uma marca-d'água invisível (SynthID). Declara também que esses sinais não dizem **se nem quanto** a imagem foi editada, não guardam o pedido e podem se perder em captura de tela ou conversão de arquivo ([OpenAI Help](https://help.openai.com/en/articles/8912793); E44). **[Inferência]** A prova do que foi alterado é o conjunto guardado pela própria empresa: original, pedido, saída intacta e comparação.

### 3.11 Onde a evidência bate nas regras fixas da empresa

Este quadro **não muda nenhuma regra**. Ele mostra as tensões para que o dono decida com a informação completa.

| Nº | Regra ou decisão da empresa | O que a evidência mostra | O que fica em aberto |
|---|---|---|---|
| 1 | "A foto real é a base; a IA não refaz a imagem inteira" | O gerador em uso redesenha todos os pixels. O fabricante diz que igualdade de pixels exige composição sobre a original (E13, E29) | Se a regra se cumpre com conferência rigorosa, ou se exige outro fluxo. Decisão do dono |
| 2 | Gerador em uso: OpenArt, GPT Image 2.6 | O formulário não expõe máscara, marcação nem `complexity`, que o fabricante recomenda para edição pontual (E15, E16) | Se vale testar o Image Editor do OpenArt ou outro modelo com máscara rígida |
| 3 | Uma imagem por pedido; não gerar de novo para corrigir | Fabricantes esperam iteração; um estudo mostra que escolher a melhor de várias melhora (E17, E22) | A regra tem custo conhecido: parte das imagens sai com defeito. A taxa é desconhecida |
| 4 | Decoração solta pode entrar | Regras de anúncio dos EUA tratam isso como imagem alterada, com aviso; a regra do Airbnb é de resultado (E41, E43) | A proposta "anfitrião ter os objetos antes de publicar" segue sem decisão desde 23/12/2026 |
| 5 | Padrão aprovado não se edita; método em uso é o Padrão 02 | O fluxo híbrido (colar pixels originais) muda o que é entregue | Só existiria como padrão novo numerado, por ordem do dono |
| 6 | Toda geração parte da foto original, nunca de imagem de IA | Fabricantes recomendam cadeia de edições; o estudo controlado favorece pedido único (E22). A regra e o estudo concordam | O híbrido usa a saída da IA como ingrediente de uma montagem, **sem segunda geração**. Se isso respeita o espírito da regra, é leitura do dono |
| 7 | Sem texto em imagem de cliente; "deixe o forno com as letras inventadas" | Texto inventado é um dos sinais de IA mais documentados (E18, E29, E34) | A regra fala de texto acrescentado; o caso do forno é defeito aceito pelo dono. Os dois convivem nos registros |
| 8 | Correção de distorção fora do método | A linha fixa do Padrão 02 pede ao gerador "Correct only the tilt". A correção recusada foi a feita **antes** de gerar, por cálculo (E10) | São coisas diferentes e as duas constam dos arquivos. Convém o dono confirmar a leitura |
| 9 | Pedido manda "neutral white" | O estudo de cores (R3) diz que, sem referência neutra da cena, a correção de branco vira gosto | O método não tem etapa de referência nem de validação com quem conhece o cômodo |
| 10 | Arrumação por edição (tirar lixeira, fios, pano) | No Arizona, arrumar por software conta como alteração (E43). O método Verti já diz: se o objeto retirado encobria defeito, a solução é nova foto | Regra estrangeira, usada como referência |
| 11 | iFood: imagem sem texto | O aviso de imagem ilustrativa não pode ir dentro da imagem; vai no cadastro do item (E42) | Pendência já listada no estudo de cores |
| 12 | Sempre a verdade | Quase todo o conhecimento sobre quais palavras produzem naturalidade vem de uma amostra por condição (E04 a E06) | Resolver exige testes com várias imagens, que só o dono pode autorizar |

---

## 4. Aplicação prática

**Aviso.** As listas 4.1 e 4.4 juntam o que a empresa já faz com o que a pesquisa encontrou. **Não foram testadas em imagens do projeto.** Os modelos de pedido da seção 4.3 e os testes da seção 4.5 são **propostas não testadas**. Nada aqui altera o Padrão 02.

### 4.1 Lista de sinais de "cara de IA" e onde olhar

"Base" indica de onde vem o sinal: **F** = fato medido ou documentado; **C** = convenção de ofício; **H** = hipótese; **P** = já observado nos testes da própria empresa.

**De longe (miniatura do anúncio e tela cheia, sem ampliar)**

| Nº | O que olhar | Onde | Sinal de problema | Base |
|---|---|---|---|---|
| 1 | Primeira impressão, em 1 a 5 segundos | Imagem inteira, pequena | Cenário de catálogo, render, "arrumado demais" | F (E32, E33); H para imóveis |
| 2 | Cor geral | Paredes brancas, teto, lençol | Branco que virou amarelado, rosado, lilás ou azulado sem razão de luz | F fraco e datado (E40); P |
| 3 | Vivacidade | Madeira, piso, tecidos | Mais viva que a original; madeira alaranjada | F (E36); P |
| 4 | Contraste e sombras | Cantos, embaixo dos móveis | Tudo igualmente claro; imagem chapada | F (E36); C (E37); P |
| 5 | De onde vem a luz | Lado iluminado dos objetos | Luz sem fonte; noite que virou dia; sem queda de luz longe da janela ou da lâmpada | F como pista relatada (E33); P |
| 6 | Tamanho do cômodo | Paredes, teto, piso | Cômodo parece maior, mais largo ou mais alto que na original | F (regras, E43) |

**Com ampliação de 100%**

| Nº | O que olhar | Onde | Sinal de problema | Base |
|---|---|---|---|---|
| 7 | Textura | Madeira, tecido, parede, piso, bancada | Liso como plástico; veio, trama ou poro ausente; textura repetida | F (E33, E34) |
| 8 | Brilho | Tampos, pisos, eletrodomésticos | Tudo com o mesmo polimento; brilho onde a original é fosca; reflexo da lâmpada liso demais | F em pessoas e comida (E34, E38); P |
| 9 | Detalhe desigual | Objeto novo contra os vizinhos | Um objeto mais nítido ou mais detalhado que o resto | F (E34); H para cômodos |
| 10 | Halos | Borda de janela, móvel contra parede clara | Faixa clara ou escura acompanhando a borda | F (E36) |
| 11 | Janela e vista | Vidros e o que se vê por eles | Vista "pintada"; vista diferente da original; painel liso que virou canelado | C (E37); P |
| 12 | Sombras | Pés de cama, mesa, bancos, objetos novos | Objeto sem sombra de contato; sombras em direções incompatíveis | F para erro grosseiro (E34, E35) |
| 13 | Reflexos | Vidro, inox, azulejo, piso brilhante, espelho | Reflexo que não mostra o que está em frente; objeto novo sem reflexo | F (E34) |
| 14 | Linhas retas | Quinas, batentes, rejuntes, bordas de bancada | Linha que ondula ou muda de direção; móvel fora de prumo | F (E34, E35); P. Ressalva: lente larga de celular também entorta |
| 15 | Padrões repetidos | Azulejos, piso, ripas, tramas | Padrão que perde o passo; emenda nova ou sumida | F com um exemplo (E34); P |
| 16 | Foco | Fundo e bordas | Fundo desfocado em cômodo pequeno; objeto fora de foco ao lado de outro nítido | F para a física do celular (E39); C |
| 17 | Nitidez forçada | Bordas de alto contraste, tecidos | Contorno duro, textura "crocante" | F para o mecanismo (E39) |

**Com ampliação de 200%**

| Nº | O que olhar | Onde | Sinal de problema | Base |
|---|---|---|---|---|
| 18 | Texto, números e marcas | Painel de forno e micro-ondas, relógio, rótulos, lombadas | Letras inventadas; palavra trocada; texto que não existia | F (E18, E29); P |
| 19 | Peças funcionais | Puxadores, fechaduras, torneiras, botões, tomadas, pés de móveis | Peça fundida, número errado, forma que não funcionaria; forma diferente da original | F em imagens de pessoas (E32, E34); P |
| 20 | Emenda de objeto novo | Contorno de manta, almofada, vaso, tapete | Borda recortada; granulação diferente; objeto atravessando outro; franja ou detalhe não pedido | F em pessoas (E34); P |

**Contra a original, lado a lado**

| Nº | O que olhar | Onde | Sinal de problema | Base |
|---|---|---|---|---|
| 21 | Contagem | Cada item da lista de fixos | Número diferente; objeto que sumiu ou surgiu | F (E29); P |
| 22 | Sobra de remoção | Onde havia objeto retirado | Mancha, sombra ou resto do objeto | P |
| 23 | Defeito fixo do imóvel | Manchas, trincas, desgastes que a original mostra | Defeito apagado ou disfarçado | F (regras, E41, E43); já consta da lista do Padrão 01 |

**No arquivo**

| Nº | O que olhar | Onde | Sinal de problema | Base |
|---|---|---|---|---|
| 24 | Tamanho e proporção | Dimensões em pixels | Proporção diferente da original; saída menor que a original | F para um canal (E29); H |

**Para pratos (iFood), somar:** brilho de verniz no alimento; luz quente e igual em tudo; porção maior, mais ingredientes ou guarnição que não existe na original; vapor ou molho acrescentado; louça ou fundo trocado (E38; **H** para os modelos atuais).

**O que não reprova sozinho.** Nitidez no quadro todo, simetria e ambiente limpo são compatíveis com foto profissional real (E34).

**Ordem de gravidade proposta [Inferência].** Reprovam por fidelidade: 6, 11 (vista), 18, 19, 21, 22, 23. Pesam mais na aparência: 4, 5, 7. Não há estudo que ordene esses sinais para interiores.

### 4.2 Como preservar os objetos originais

**O que o texto do pedido faz.**
- Reduz a margem de invenção quando nomeia cada peça com quantidade, cor, material, desenho e posição (E12, E25; P).
- Segura contagens quando diz o número exato e o estado final ("exactly two… in the entire image") (P, uma amostra).
- Limita objetos novos quando traz lista fechada ("only these") (P, com outras variáveis mudando junto; E11).
- Mantém a luz quando descreve a fonte que existe e proíbe a troca ("Do not turn it into daylight") (P).

**O que o texto não garante.**
- Pixels iguais em nenhuma parte da imagem (E13, E14).
- Texto pequeno e marcas legíveis (E18, E29).
- Detalhe que a foto original não mostra com clareza. O modelo não tem a informação e inventa (P: marca do forno).
- Que corrigir um item não mexa em outro (P: E05).
- Repetição: o mesmo texto não gera a mesma imagem duas vezes (registrado no Padrão 01).

**Opções além do texto.**

| Opção | O que é | O que exige | Custo ou limite | Situação diante das regras |
|---|---|---|---|---|
| A. Devolver pixels originais sobre a saída (composição pontual) | Depois de gerar, alinhar a saída à original e colar da **original** as regiões que não deviam mudar e mudaram: marca do forno, fechadura, pés, puxadores | Par original e saída; alinhamento por pontos (roda em Python, já disponível); máscara da região desenhada ou revisada por alguém | Só funciona se a forma na saída estiver no mesmo lugar. Emenda pode aparecer se a luz mudou muito. Recomendada pelo fabricante (E13); viabilidade vista só em teste sintético (E45) | Não é nova geração. Muda o que é entregue: proposta, dependeria de padrão novo |
| B. Fluxo híbrido completo | A original vira a base. Da saída vêm só a luz e a cor largas e as regiões de decoração nova e de arrumação | O mesmo da opção A, mais a escolha do raio de transferência e máscaras das áreas novas | Halo ou sombra fantasma onde o gerador redesenhou uma forma. Perde parte das sombras de contato e reflexos novos. Não testado com saída real | Atende melhor "a foto real é a base". Muda o método aprovado: só por ordem do dono |
| C. Modelo com máscara rígida | Pintar a área onde a mudança pode acontecer; o resto fica travado pixel a pixel (FLUX 3.1, Nano Banana 3, FLUX.1 Fill, preenchimento da Adobe) | Outro modelo ou ferramenta; alguém para pintar a máscara com margem para sombra e reflexo | Serve só para mudança local (pôr a manta, tirar a lixeira). Não corrige luz e cor do cômodo. Disponibilidade no OpenArt não verificada (E19) | Troca de gerador ou de ferramenta: decisão do dono |
| D. Marcação por círculo no Image Editor do OpenArt | Circular a área e escrever a mudança, com o mesmo modelo | Usar outra ferramenta do OpenArt | No GPT Image a marcação é orientação, não trava (E14). O fabricante manda conferir o resto da imagem. Não verificado em 2k | Mesmo gerador. Não testado |
| E. Edição clássica, sem geração | Exposição, curvas, balanço de branco, ajustes por área, ruído, nitidez | Editor de fotos com operador treinado, ou valores aplicados por Python e julgados a olho | Preserva tudo. Não arruma, não acrescenta decoração, não cria luz que a foto não tem. Com um JPEG de celular, o ganho é limitado (E43) | Tentativa de 23/12/2026 foi reprovada pelo dono (E08) |
| F. Montagem real e nova foto | Pôr a manta e a almofada de verdade, arrumar o cômodo e fotografar de novo | Acesso ao imóvel ou orientação ao anfitrião | Depende de terceiros. Elimina a questão da decoração digital | É a saída que o parecer do estudo de cores aponta para a foto publicada |
| G. Gerar várias e escolher | Pedir 2 a 8 imagens e ficar com a melhor | Créditos; tempo de conferência | Melhora a chance de uma imagem sem defeito (E22) | **Contraria a regra "uma imagem por pedido".** Registrada só para que o custo da regra fique claro |

**O que nenhuma opção resolve.** Detalhe ilegível na original (uma marca borrada) não pode ser "preservado" com mais nitidez por ninguém. As saídas honestas são duas: manter a região como está na original, pela opção A, ou aceitar e declarar o defeito.

**Ampliadores.** **[Fato]** Fabricantes de ampliadores separam modelos "fiéis" de modelos generativos, que "adicionam detalhe novo" (E48). **[Inferência]** Ampliar a saída com ampliador generativo soma uma segunda fonte de textura inventada. Se for preciso ampliar, usar modo declarado como fiel e conferir de novo.

### 4.3 Como montar o pedido

> **PROPOSTA NÃO TESTADA.** O Padrão 02 é o método em uso e não foi alterado. O modelo abaixo junta o Padrão 02 com o que os guias dos fabricantes recomendam. Só vira método se o dono mandar, como padrão novo numerado, depois de teste.

**Princípios, com a origem de cada um.**

| Princípio | Origem | O Padrão 02 já faz? |
|---|---|---|
| Dizer que é edição da mesma foto, que será comparada com o lugar real | P; E12 | Sim |
| Separar "o que muda" de "o que fica", em blocos com rótulo | E12 | Sim |
| Cada mudança com lugar e resultado final, numerada | E25 (formato "edit record" da BFL) | Em parte |
| Inventário nominal: quantidade, cor, material, desenho, posição | E12, E25; P | Sim |
| Uma linha própria para o que o gerador costuma trocar: forno, fechaduras, tomadas, pés, azulejo, painéis de janela | P | Sim |
| Estado positivo junto da negativa ("The countertop is empty") | E20 | Em parte |
| Luz descrita pela fonte que existe; noite continua noite | P; E24 | Sim |
| Uma só correção de cor, dita com o alvo ("the white tiles look neutral") | Cores v2, R3 | Em parte |
| Pedir "real photograph" e preservar as irregularidades que a foto já tem | E24 | Sim |
| Cláusula para o que não dá para ler na original | Kit Verti; E18 | **Não** |
| Menos operações simultâneas | E21 | Não avaliado |
| Sem palavras de clima ou de qualidade ("luxury", "stunning", "8k", "cinematic") | E23 | Sim: o Padrão 02 não usa nenhuma |
| Sem pedir efeitos de câmera novos (grão, lente, filme) numa edição | E24; hipótese | Em parte: pede "very fine, even grain" |

**O que incluir.** Só o que se vê na foto. Nomes concretos. Contagens. Posição em relação a algo fixo ("to the right of the refrigerator").

**O que evitar.**
- Material que a foto não confirma ("walnut", "linen"). O método Verti já avisa: descreva o detalhe observável.
- Pronomes e vaguezas ("it", "this area", "the rest").
- Verbos amplos ("transform", "enhance", "improve", "redesign").
- Duas instruções de luz que se contradizem.
- Mais de uma imagem de referência.
- Repetir a mesma restrição várias vezes dentro do pedido. Nenhuma fonte recomenda isso.

**Antes de escrever.** Conferir a proporção da foto original. O padrão do OpenArt é 4:3 (E16). **[Hipótese]** Se a original tiver outra proporção, o modelo terá de recompor a cena.

**Modelo comentado (interiores).** Os colchetes são campos a preencher. O texto entre colchetes não vai para o gerador.

```text
Edit the attached photo of a real [room type] in a vacation rental. The result must be the same photograph of the same room, as if a professional interior photographer had taken it on the same day after someone tidied up. Guests will compare the image with the actual place.

CHANGES (make only these):
1. Remove: [loose item and where it is], [loose item and where it is]. Where each item was, show the original surface behind it: [surface as seen in the photo]. [That surface] is empty.
2. Move: [loose furniture, exact count] to [position relative to a fixed element]. There are exactly [N] [items] in the entire image.
3. Add: [object, color, material, exact place], resting on [surface], with a soft contact shadow that matches the existing light. Add nothing else.
4. Light and color: keep the existing light from [the real source: the ceiling lamp / the window on the left]. [One correction only, for example: Remove the bluish cast so the white tiles look neutral.] Keep the same shadow directions, the same reflections, and the same falloff toward the corners. [At night: The window stays dark. Do not turn it into daylight.]

KEEP IDENTICAL (do not redraw, restyle, replace, or renovate):
- [fixed element: count, color, material, design detail, position]
- [fixed element: count, color, material, design detail, position]
- [each detail the model tends to change, one line each, with counts: oven front, handles, locks, outlets, furniture legs, tile joints, window panels]
- Walls, floor, ceiling, the window, and the view through it. The room keeps its size and proportions.

UNREADABLE DETAILS: If a label, a brand name, or a small part cannot be read clearly in the original photo, keep it exactly as it appears there, equally unclear. Do not invent letters, numbers, or parts.

LIGHT AND MATERIALS: [the Padrão 02 realism field for this room: Source, Shadows, Reflections by material, Weight, Form, Surface — only what exists in the room]

CAMERA: Same viewpoint, same framing, same aspect ratio and orientation as the attached photo. [Line that exists in Padrão 02: Correct only the tilt, keeping the vertical lines of the architecture straight.]

PHOTO LOOK: A real photograph, not a rendering. Preserve the irregularities the original already shows: different grain in each piece of wood, small creases in fabric, joints, and light signs of use. Restrained colors. White surfaces keep their texture. No cinematic lighting, no dramatic color grading, and no heavy retouching.

EXCLUSIONS: No added text, logos, or watermarks. No flowers. No people. One image.
```

**Comentário, bloco por bloco.**

| Bloco | Para que serve | Diferença em relação ao Padrão 02 | Base |
|---|---|---|---|
| Abertura | Define a tarefa como edição da mesma foto e avisa da comparação | Quase igual | P; E12 |
| CHANGES | Lista fechada e numerada do que muda, cada item com lugar e resultado | No Padrão 02 as mudanças vêm **depois** do inventário e em três blocos (Tidying, New objects, Light). Aqui vêm antes e juntas. A ordem é variável de teste, não erro comprovado | E25, E27 |
| CHANGES, item 1 | Diz o que aparece no lugar do objeto retirado | Novo. Mira a "sobra da lixeira" | E20; P |
| CHANGES, item 3 | Só decoração solta permitida pela empresa: manta, almofada, roupa de cama, tapete, vaso simples vazio, livro liso. Na versão simples: "Add: nothing." | Igual na regra | E01 |
| CHANGES, item 4 | Mantém a fonte de luz real e pede **uma** correção de cor com alvo | O Padrão 02 pede "neutral white". Sem referência neutra da cena, isso é gosto (Cores v2, R3) | Cores v2 |
| KEEP IDENTICAL | Inventário nominal | Igual no conteúdo; em linhas separadas, para facilitar a conferência depois | E12, E25; P |
| UNREADABLE DETAILS | Diz o que fazer onde a foto não tem informação | Novo. Vem do kit Verti e não está no Padrão 01 nem no 02 | Kit Verti; E18 |
| LIGHT AND MATERIALS | Lugar do campo de realismo, que é decisão do dono de 24/12/2026 | Igual. Variável de teste: sem a frase que pede grão | E06 |
| CAMERA | Trava a câmera | Igual. A linha da inclinação é do padrão aprovado; ver tensão 8 da seção 3.11 | P |
| PHOTO LOOK | Pede fotografia real e preservação do que já existe | Mais curto que o bloco "Realism" fixo; acrescenta as três exclusões que a OpenAI usa | E24 |
| EXCLUSIONS | Regras fixas da empresa | Igual | E01 |

**Exemplo preenchido (quarto fictício, versão simples; não é de cliente).**

```text
Edit the attached photo of a real bedroom in a vacation rental. The result must be the same photograph of the same room, as if a professional interior photographer had taken it on the same day after someone tidied up. Guests will compare the image with the actual place.

CHANGES (make only these):
1. Remove: the remote control and the sheet of paper on top of the dresser. The dresser top is empty and shows its original dark wood surface.
2. Move: nothing.
3. Add: one sand-colored cotton throw laid across the foot of the bed, resting on the mattress, with uneven folds and a soft contact shadow that matches the existing light. Add nothing else.
4. Light and color: keep the existing daylight from the window on the left. Remove the yellowish cast so the white sheet looks neutral. Keep the same shadow directions, the same reflections on the floor, and the same falloff toward the corner by the wardrobe.

KEEP IDENTICAL (do not redraw, restyle, replace, or renovate):
- One double bed with a dark base and a headboard made of three dark planks with gaps between them.
- Exactly two pillows.
- One wooden wardrobe with two doors, two vertical handles, and two drawers; the lock and key are on the upper drawer; four round feet.
- One low dark dresser in the foreground.
- One electrical outlet on the wall to the right of the bed.
- Marbled porcelain tile floor with the joints visible in the photo and no additional joints.
- Walls, floor, ceiling, the window, and the view through it. The room keeps its size and proportions.

UNREADABLE DETAILS: If a label, a brand name, or a small part cannot be read clearly in the original photo, keep it exactly as it appears there, equally unclear. Do not invent letters, numbers, or parts.

LIGHT AND MATERIALS: Source: window light from the left; brightness falls off gradually toward the wardrobe. Shadows: the wardrobe feet, the bed base, and the dresser each have a thin contact shadow on the floor. Reflections by material: soft sheen on the headboard planks; restrained reflection on the porcelain tile; no sheen on fabric. Weight: the pillows give in the center; the throw falls with gravity, with no fringe. Form: the wardrobe stands plumb, with doors and drawers aligned. Surface: wood grain at the correct scale; signs of use only where the original photo already shows them.

CAMERA: Same viewpoint, same framing, same aspect ratio and orientation as the attached photo.

PHOTO LOOK: A real photograph, not a rendering. Preserve the irregularities the original already shows: different grain in each piece of wood, small creases in fabric, joints, and light signs of use. Restrained colors. White surfaces keep their texture. No cinematic lighting, no dramatic color grading, and no heavy retouching.

EXCLUSIONS: No added text, logos, or watermarks. No flowers. No people. One image.
```

**Modelo para prato (iFood).** Nenhum fabricante publica modelo para foto de comida; este é adaptação. Antes de usar, valem as pendências da [seção 4.9 do estudo de cores](Cores%20luz%20e%20emo%C3%A7%C3%B5es%20v2.md) sobre o aviso de imagem ilustrativa.

```text
Edit the attached photo of a real dish from a restaurant menu. The result must be the same photograph of the same dish, as if a professional food photographer had taken it at the same table. Customers will compare the image with the dish they receive.

CHANGES (make only these):
1. Light and color: keep the existing light direction. [One correction only, for example: Remove the yellowish cast so the white plate looks neutral.] The food keeps its real colors.
2. Remove: [loose item outside the plate, and where it is]. The table surface there is empty.

KEEP IDENTICAL (do not redraw, restyle, or replace):
- The same dish, with the same portion size.
- [each visible ingredient, with count or amount and position]
- The same plate, the same cutlery, the same table surface, and the same background.

UNREADABLE DETAILS: If a label or a small part cannot be read clearly in the original photo, keep it exactly as it appears there. Do not invent letters or parts.

CAMERA: Same viewpoint, same framing, same aspect ratio and orientation as the attached photo.

PHOTO LOOK: A real photograph. Moist food stays moist and dry crusts stay dry, as in the original. No added gloss, steam, sauce, garnish, or ingredients. No cinematic lighting and no heavy retouching.

EXCLUSIONS: No added text, logos, or watermarks. No flowers. No people. One image.
```

### 4.4 Rotina de conferência para uma única imagem

Feita para a regra "uma imagem por pedido". O resultado da rotina é **um relato**, nunca uma nova geração.

**Antes de gerar.**
1. Lista de fixos do cômodo pronta, com quantidades. É a mesma que entra no pedido.
2. Proporção da foto original anotada.
3. Cópia intacta da foto original guardada.

**Depois de gerar.**

| Passo | O que fazer | Tempo aproximado | Resultado |
|---|---|---|---|
| 1. Arquivo | Guardar o arquivo exatamente como veio, sem converter. Ver dimensões e proporção | 1 min | Sinal 24 |
| 2. Miniatura | Olhar a imagem pequena por 1 a 5 segundos e anotar a primeira impressão, antes de qualquer análise | 1 min | Sinal 1 |
| 3. Tela cheia | Cor, vivacidade, contraste, de onde vem a luz, tamanho do cômodo | 2 min | Sinais 2 a 6 |
| 4. Lado a lado, contagem | Original e saída na mesma escala. Contar cada item da lista de fixos nas duas | 3 a 5 min | Sinais 21 a 23 |
| 5. Ampliação a 100% | Textura, brilho, halos, janela e vista, sombras, reflexos, linhas, padrões, foco | 5 min | Sinais 7 a 17 |
| 6. Ampliação a 200% | Texto e marcas; peças funcionais; emendas de objeto novo. Sempre contra a original | 5 min | Sinais 18 a 20 |
| 7. Medição (opcional, por Python) | Claridade e tom em áreas fixas (azulejo, lençol, madeira), como o projeto já mede. Alinhar por pontos para saber se a câmera "andou". Mapa de diferenças para indicar onde ampliar | 5 min | Números de apoio. **Não aprovam nem reprovam** (E46, E47) |
| 8. Fidelidade digital | Escrever três listas: o que foi apagado, o que foi acrescentado, o que foi trocado | 3 min | Base da conferência antes de publicar ([Cores v2, seção 4.9](Cores%20luz%20e%20emo%C3%A7%C3%B5es%20v2.md)) |
| 9. Entrega | Uma imagem só, com original e saída lado a lado, mais a lista de defeitos, cada um com o lugar | 2 min | Decisão do dono |

**Como classificar cada defeito no relato.**
- **Fidelidade:** algo fixo mudou, sumiu ou surgiu. Não se compensa com beleza.
- **Aparência:** sinal de IA ou de tratamento exagerado, sem mudança de objeto.
- **Aceito por decisão anterior:** por exemplo, letras inventadas na marca do forno, enquanto a ordem do dono valer.

**Dois cuidados.**
- A pessoa que conferiu sabe o que procurar; o hóspede não. **[Hipótese]** Uma pergunta cega a alguém de fora ("alguma coisa nesta foto parece estranha?") mede o que a rotina não mede. O método Verti propõe uma escolha cega; nunca foi feita.
- O balanço de branco se confere com referência. Sem cartão cinza e sem alguém que conheça o cômodo, a correção é gosto, e isso deve ser dito ao cliente ([Cores v2, R3](Cores%20luz%20e%20emo%C3%A7%C3%B5es%20v2.md)).

**O que guardar de cada trabalho** (no Google Drive, nunca no repositório público): foto original como recebida; lista de fixos; texto exato do pedido; gerador, modelo, parâmetros, data; arquivo de saída sem conversão; comparação lado a lado e lista de defeitos; o que foi dito ao cliente sobre decoração acrescentada. Isso coincide com a lista que o parecer do estudo de cores já propôs. **[Fato]** O metadado de origem da OpenAI não substitui esse registro (E44).

### 4.5 Testes propostos

**Regras dos testes.**
- Cada teste muda **uma** variável. Todo o resto fica igual: mesma foto original, mesmo gerador, mesmos parâmetros.
- Cada pedido gera **uma** imagem. Ninguém gera de novo para "melhorar" o resultado de um teste.
- Os testes T0 a T3 **não geram imagem nenhuma**.
- Os testes T4 a T12 pedem imagens fora do fluxo de entrega. O dono já disse "está fazendo muitas imagens". **Eles só acontecem por ordem expressa dele**, com o número de imagens combinado antes.
- Uma imagem por condição é indício. O resultado se escreve assim, sem conclusão de causa.
- Texto de teste fica fora da pasta do Padrão 02. Padrão aprovado não se edita.
- A conferência usa a rotina da seção 4.4, com a mesma lista de fixos nas duas condições.

**Sem gerar imagem.**

| Teste | Pergunta | Como fazer | O que observar |
|---|---|---|---|
| T0 | A lista da seção 4.1 separa as imagens que o dono aprovou das que reprovou? | Aplicar a lista às imagens já existentes: aprovadas e reprovadas (por exemplo, a cozinha da rodada 7) | Quais sinais aparecem só nas reprovadas. Sinais que nunca separam saem da lista |
| T1 | A composição funciona com uma saída real do gerador? | Com um par já existente (original e saída aprovada), fora do repositório: alinhar, colar da original uma região pequena (marca do forno ou fechadura) e, à parte, montar o híbrido completo | Emenda visível ou não a 100% e 200%; halo em volta de formas redesenhadas; quantos pontos coerentes o alinhamento achou |
| T2 | O arquivo baixado do OpenArt traz o metadado de origem? | Enviar um arquivo já baixado, sem conversão, à página de verificação da OpenAI | Sim ou não. Informa o que guardar |
| T3 | As saídas mantêm a proporção das originais? | Comparar dimensões de originais e saídas já existentes | Proporção igual ou diferente |
| T3b | Qual é a taxa de defeito no trabalho normal? | Em cada entrega real, registrar a lista de defeitos da rotina. Nenhuma imagem a mais | Depois de 20 ou 30 entregas, quantas saíram sem defeito de fidelidade. É o único jeito de estimar a taxa respeitando a regra |

**Com geração (uma imagem por pedido, por ordem do dono).**

| Teste | Variável única | Condição A (atual) | Condição B | O que observar | Origem da ideia |
|---|---|---|---|---|---|
| T4 | Cláusula "unreadable details" | Pedido do Padrão 02 | O mesmo, mais a cláusula | Marca do forno e outros textos a 200% | Kit Verti; E18 |
| T5 | Trecho "interrupted at the joints" | Pedido final da cozinha | O mesmo, com o trecho de volta | Reflexo da lâmpada nos azulejos | Pendência escrita no Padrão 02 |
| T6 | Frase do grão | Campo de realismo atual | O mesmo, sem "very fine, even grain" | Textura de madeira e parede a 100% | Hipótese da seção 3.7 |
| T7 | Bloco fixo "Realism" | Com o bloco | Com o bloco "PHOTO LOOK" curto no lugar | Sinais 2 a 8; contagem de fixos | E21, E24 |
| T8 | Ordem dos blocos | Inventário antes das mudanças | Mudanças antes do inventário | Contagem de fixos; sinais 18 a 22 | E27 |
| T9 | Qualidade | `medium` | `high` | Texto, peças pequenas e padrões a 200%; custo em créditos | E16; definição oficial do parâmetro |
| T10 | Estado positivo | Só a negativa onde hoje é só negativa | Negativa mais o estado positivo ("is empty", "stays dark") | Sobra de remoção; objetos não pedidos | E20 |
| T11 | Número de operações | Um pedido com todas as mudanças | Um pedido só com luz e cor, sem arrumar nem acrescentar | Contagem e peças pequenas. Mede quanto a arrumação e a decoração custam em fidelidade | E21 |
| T12 | Ferramenta | Imagem-para-imagem | Image Editor do OpenArt com círculo, só para pôr a manta, a partir da original | O resto da imagem ficou igual? Aceita 2k? | E14, E16 |

**Como ler um resultado.** Se B sair melhor que A numa imagem, a frase correta é: "em uma amostra, B saiu sem o defeito X". Para afirmar mais, é preciso repetir o par em outras fotos. O parecer de revisão do estudo de cores traz um anexo sobre quantas pessoas ou repetições um teste precisa ([Revisão, Anexo A](Revisao%20Cores%20luz%20e%20emo%C3%A7%C3%B5es%20v1%20corrigida.md)).

**Ordem sugerida.** T0, T3 e T2 primeiro: custam minutos e nenhuma imagem. Depois T1, que decide se a opção de composição merece ir ao dono. Dos testes com geração, T4 e T5 miram defeitos já vistos.

---

## 5. Método e fontes

### 5.1 Como este relatório foi feito, e o que foi lido

**Quem leu o quê.** A pesquisa foi feita em duas etapas. Na primeira, em 25 e 26/12/2026, quatro notas de pesquisa foram escritas, cada uma com suas buscas e leituras. Na segunda, este relatório foi redigido a partir das notas. **Quem redigiu não abriu nenhuma página externa**: leu as quatro notas na íntegra e confiou nas marcas de leitura que elas trazem.

| Material | Grau de leitura na redação |
|---|---|
| `research_notes/Imagem realista sem cara de IA/decisoes_e_testes_do_projeto.md` | Íntegra |
| `…/sinais_de_ia_e_de_foto_real.md` | Íntegra |
| `…/prompts_para_edicao_de_imagem.md` | Íntegra |
| `…/fluxos_fieis_e_conferencia.md` | Íntegra |
| `docs/estudos/roteiro-pesquisador-profissional.md` | Íntegra |
| `padroes/02-interiores-realismo/PADRAO.md` e `pedido-fixo.txt` | Íntegra |
| `DECISOES.md` | Últimos oito registros; o resto pelas notas |
| `Cores luz e emoções v2.md` | Em parte: cabeçalho, início da seção 1, seção 3.6, R1 a R5, seções 4.8 e 4.9, decisões do dono e tabela de contestação |
| `Revisao Cores luz e emoções v1 corrigida.md` | Só os títulos e os trechos que as notas citam |
| Imagens do projeto | Nenhuma foi aberta. Nenhuma imagem foi gerada |

**Graus de leitura das fontes externas (como as notas registram).**
- **Íntegra:** documentação do Diffusers sobre preenchimento; aba 2.6 do guia de pedidos da OpenAI; página de avaliação de imagens da OpenAI; duas páginas da BFL; esquema do modelo no OpenArt; páginas arquivadas da Adobe.
- **Em parte, por leitura direta:** guia de Kamali et al. (2024); Califano e Spence (2024); Čadík et al. (pré-publicação).
- **Em parte, por ferramenta de extração** (a ferramenta abre a página e responde a perguntas; números merecem conferência no original): Kamali et al. (2025); Högemann et al. (2025); Sarkar et al. (2024); Delbracio et al. (2021); PhotoWorkout; GIE-Bench; guias do Google, Seedream e OpenArt; regras da CRMLS, ARMLS, Canopy e NAR; página de precisão do Airbnb; página de procedência da OpenAI.
- **Só resumo:** Nebioglu et al. (2026); T2I-NSI; Complex-Edit (resumo e trechos); LPIPS; DreamSim; ImgEdit.
- **Só trecho de busca** (a categoria mais fraca): Nightingale et al. (2019); Corvi et al. (2023); reportagens sobre o iFood; Zhang et al. (2022); estudos de publicidade com rótulo de IA; medição de cor da Freepik.
- **Inacessíveis:** Freepik (erro 403); Tecnoblog (403); páginas de ajuda da Adobe em acesso direto (403); documentação do OpenCV (403; usado o texto-fonte no GitHub); PDF do PIE-Bench (acima do limite); guia Kontext da BFL (404; usada cópia arquivada de 05/08/2025).

### 5.2 Registro da busca e critérios de seleção

**Onde e quando.** Buscador com resultados dos EUA e abertura direta de páginas, em 25 e 26/12/2026. Idiomas: inglês e português. Arquivos do repositório lidos em 25/12/2026.

**Consultas principais (resumo; a lista completa está nas notas).**
- Detecção humana de imagens de IA; taxonomia de artefatos; geometria projetiva em imagens geradas; sombras e reflexos em forense.
- Tom amarelado do GPT Image; análises do GPT Image 2, 2.5 e 2.6; comparações com outros modelos.
- HDR e mapeamento de tons; erros de edição em fotos de imóveis; mobília virtual e confiança do comprador.
- Imagens de comida por IA e preferência; rótulo de IA em publicidade e turismo; imperfeição e autenticidade.
- Guias oficiais de pedido: OpenAI, Google, BFL, BytePlus, Qwen, Adobe; guias do OpenArt.
- Estudos sobre edição por instrução: preservação de fundo, complexidade da instrução, negação.
- Regras de anúncio para imagens alteradas; política do Airbnb; regras do iFood (em português).
- Métricas de preservação (PIE-Bench, GIE-Bench, LPIPS, DreamSim); alucinação em ampliadores; reiluminação por IA.
- C2PA, SynthID e rótulos de plataforma.

**Critérios de inclusão.** Documentação do fabricante do modelo em uso, com versão; estudos com método descrito; regras escritas de plataforma; registros datados do próprio projeto. **Critérios de exclusão.** Números vistos só em trecho de busca sem origem rastreada (por exemplo, um levantamento sobre fotos de hotéis e médias de acerto de estudos anteriores) não foram usados. Guias de terceiros não abertos ficaram fora.

**Publicações agrupadas por repetirem a mesma origem.** Guia de 2024 e artigo de 2025 de Kamali et al. (mesma taxonomia); notícia da NAR e o perfil de ambientação que ela cita; nota da universidade e artigo de Califano e Spence.

**Aviso de data.** A documentação dos fabricantes muda rápido e quase nunca tem data visível. O guia da OpenAI que em 2025 tratava do modelo 1.5 hoje abre como guia do 2.6 no mesmo endereço. Tudo o que é de fabricante vale para o acesso de 26/12/2026.

### 5.3 Tabela de evidências

| Código | Afirmação | Fonte e local exato | O que demonstra | Limite ou contraponto | Confiança e motivo |
|---|---|---|---|---|---|
| E01 | As regras fixas da empresa (foto original como base; IA não refaz a imagem inteira; só decoração solta; sem flor; sem texto; inglês americano; uma imagem por pedido; lado a lado; sem correção de distorção; Padrão 02; sempre a verdade) | `DECISOES.md:26-72`; `CLAUDE.md`, seção "Regras"; `padroes/README.md:9-15` | Decisões do dono, com data e palavras dele | Duas regras mudaram no caminho (objetos; refazer) | Alta: registro direto |
| E02 | Gerador em uso: OpenArt, `gpt-image-2-6-sunburst`, imagem-para-imagem, só a original, 2k, qualidade média, uma imagem; saídas de 1792 × 1344 e 1344 × 1792 | `docs/geradores.md:8-10`; `docs/metodo-verti/rodada-9-padrao-01-no-openart.md:6-7` | Configuração real | Sem registro de semente nem de parâmetro de proporção | Alta |
| E03 | O pedido do Padrão 02 tem 726 palavras (cozinha) e 576 (quarto), 19 negações na cozinha, e reúne várias operações | Saída de `padroes/02-interiores-realismo/gerar.py` sobre os dois exemplos, contada nas notas em 25 e 26/12/2026 | Tamanho e forma do pedido atual | Contagem feita por `wc`; só dois exemplos existem | Alta |
| E04 | O gerador segura câmera e móveis grandes e troca detalhes pequenos e repetitivos (20 defeitos catalogados) | `docs/geradores.md:31-52`; `docs/metodo-verti/rodada-5.md` a `rodada-9…md`; `padroes/01-interiores-natural-en/LEIA.md:8-9` | Padrão de erro do caminho em uso | Uma amostra por condição; conferência feita pelo assistente | Média |
| E05 | Correção por texto consertou o alvo e outro defeito apareceu; a cozinha final saiu mais saturada que a "com bug" | `docs/geradores.md:37-38`; `padroes/02-interiores-realismo/PADRAO.md` ("A melhorar"); `DECISOES.md:66` | Limite da correção por texto | Dois casos; não separa texto de variação | Baixa-média |
| E06 | Efeito do campo de realismo: ganho mais claro na manta; luz e reflexos mudaram pouco | `padroes/02-interiores-realismo/PADRAO.md` ("O que o teste mostrou") | Único registro do efeito do campo | Uma amostra; sem comparação com e sem o campo | Baixa |
| E07 | Nenhuma versão tinha branco estourado; diferença de 2 a 3 pontos de claridade e madeira mais fria no ChatGPT | `docs/geradores.md:20-30` | A impressão do dono e a medição diferem | Duas fotos; método de medição sem script guardado | Média-baixa |
| E08 | Tratamento só por código foi reprovado pelo dono ("parece uma foto amadora") | `DECISOES.md:38-39`; `docs/metodo-verti/historico-rodadas-1-a-4.md:11,32-34` | Edição sem IA, na forma tentada, não agradou | Uma tentativa; não testou composição sobre a original | Alta para o fato |
| E09 | Cozinha da rodada 7 com "aspecto de falso"; seis causas supostas, trocadas juntas; único juiz foi o dono | `DECISOES.md:53-54`; `docs/metodo-verti/rodada-8-realismo.md:8-9` | A causa da cara de falso não foi isolada | Diagnóstico visual, não medido | Alta para o fato; baixa para as causas |
| E10 | Endireitar a foto antes de gerar reduziu a inclinação e cortou parte da cena; foi recusado pelo dono | `docs/geradores.md:42-53`; `DECISOES.md:68`; `ferramentas/endireitar.py:1-4` | Fora do método | A linha "Correct only the tilt" continua no texto fixo do Padrão 02 | Alta |
| E11 | O mesmo modelo inventou manta e colcha com um pedido (rodada 5) e não inventou objeto com o Padrão 01 (rodada 9) | `docs/metodo-verti/rodada-5.md:31-32`; `rodada-9…md:8-9` | Indício de que o pedido pesa | Mudaram também a foto e a referência | Baixa |
| E12 | Para editar: dizer "change only X", listar o que preservar, declarar exclusões; usar seções com rótulo | OpenAI, "GPT-Image-2.6 prompting guide", Prompting fundamentals, <https://developers.openai.com/api/docs/guides/image-prompting> (sem data; acesso 26/12/2026) | Recomendação do fabricante do modelo em uso | Sem taxa de acerto | Alta: aba 2.6 lida na íntegra |
| E13 | Se uma parte precisa ficar idêntica pixel a pixel, compor a edição sobre a original | Mesmo guia, seção "Migrate an existing workflow" | O fabricante não promete preservação exata por texto | Composição serve para edição local | Alta: frase literal |
| E14 | A máscara no GPT Image é orientação; detalhes podem mudar mesmo em edição em turnos | OpenAI, "Image generation", seções "Edit an image using a mask" e "Stable multi-turn edits", <https://developers.openai.com/api/docs/guides/image-generation> | O gerador não trava pixels | Página lida em parte | Alta |
| E15 | `complexity` tem padrão `high`; para edição pontual, começar com `low`; alta pode trazer mudanças indesejadas | Guia de pedidos, "Model parameters" e "Compare complexity"; guia de geração, "Set image complexity" | Existe um controle oficial ligado a mudanças não pedidas | Efeito em fotos de interiores não medido | Alta para o texto; baixa para o efeito no caso |
| E16 | O OpenArt, para este modelo em imagem-para-imagem, não expõe máscara, marcação, `complexity` nem fidelidade; qualidade até `high`; proporção padrão 4:3; 1 a 8 imagens | Esquema devolvido pela ferramenta do OpenArt em 26/12/2026 (sem endereço público); OpenArt, blog, 12/12/2026, <https://openart.ai/blog/gpt-image-2-6-prompt-guide/> | Limite do caminho usado | O Image Editor é outra ferramenta, não verificada | Alta: leitura direta |
| E17 | Fabricantes esperam iteração e mais de um resultado | Google, "Best Practices", <https://aistudio.google.com/docs/image-generation>; BFL, "Prompting Basics", <https://docs.bfl.ml/guides/prompting_unified_basics.md>; OpenAI, guia de pedidos | A regra de uma imagem por pedido vai contra a prática indicada | É decisão registrada do dono | Alta |
| E18 | Texto pequeno, elementos de marca e composição precisa são limites declarados | OpenAI, "Image generation", seção "Limitations" | Explica letras inventadas | — | Alta |
| E19 | Há travas reais de pixel em outros modelos: FLUX 3.1 (máscara pintada), Nano Banana 3 (máscara rígida), FLUX.1 Fill, Adobe (seleção) | BFL, <https://docs.bfl.ml/flux_3_1/flux31_image_edit.md> e <https://docs.bfl.ml/flux_1_fill.md>; Google, "Hard mask-based editing"; Adobe, páginas arquivadas | Alternativa técnica quando preservar é exigência | Sombras e reflexos pedem margem; disponibilidade no OpenArt não verificada; a Adobe não usa a expressão "idêntico pixel a pixel" | Alta para BFL e Google; média para Adobe |
| E20 | Negativas: BFL e Google mandam reescrever em positivo; a OpenAI usa exclusões; modelos de geração do zero suprimem mal o que foi negado | BFL, <https://docs.bfl.ml/guides/prompting_unified_technical.md>; Google, "Best Practices"; OpenAI, guia de pedidos; Gautam et al., T2I-NSI, arXiv 2611.09304, resumo, <https://arxiv.org/abs/2611.09304> | Divergência entre fabricantes; risco medido em geração | O estudo não trata de edição nem do 2.6; só resumo lido | Alta para o que cada um diz; média para o risco |
| E21 | Não há prova de que pedido longo dilui; mais operações no mesmo pedido pioram preservação e estética e deixam a saída mais sintética | BFL, <https://docs.bfl.ml/guides/prompting_unified_building.md>; BytePlus, <https://docs.byteplus.com/en/docs/ModelArk/1829186>; Yang et al., Complex-Edit, arXiv 2504.13143, 17/04/2025, resumo, <https://arxiv.org/abs/2504.13143> | O risco é o número de operações, não o de palavras | Modelos de 2025, sem GPT Image 2.x; ausência de alerta não é prova | Média |
| E22 | Edição em cadeia degrada mais que instrução única; escolher a melhor de várias melhora | Complex-Edit, resumo; Black Forest Labs, arXiv 2506.15742, Limitations, <https://arxiv.org/html/2506.15742> | Apoia pedido único; mostra o custo de não gerar várias | Contraria "uma mudança por vez" dos fabricantes | Média |
| E23 | Palavras de clima e de qualidade são vagas ou inúteis; trocar por coisas visíveis | OpenArt, blog, 12/12/2026; BFL, "Building a Good Prompt"; BytePlus; OpenAI, guia de pedidos | Convergência | Nenhuma fonte prova que causam cara de IA | Média para "pouco úteis"; baixa para "causam" |
| E24 | Para foto real: pedir "real photograph"; evitar luz de cinema, gradação dramática e retoque pesado; especificação de câmera é pista de aparência | OpenAI, guia de pedidos, "Prompting fundamentals", "Insert a person into a scene", "Control style and lighting" | Formulação oficial | Exemplos com pessoas e de geração do zero | Média-alta |
| E25 | Nomear cada elemento a preservar; para várias mudanças, um registro com cada mudança e a lista do que fica | BFL, <https://docs.bfl.ml/guides/prompting_editing_single_reference.md>; Google, "High-fidelity detail preservation"; BytePlus | Três fabricantes convergem | Sem teste comparativo publicado | Média-alta |
| E26 | Conferir com verificações separadas para "mudança feita" e "resto preservado"; recorte ampliado ajuda o revisor | OpenAI Cookbook, "Image Evals", <https://developers.openai.com/cookbook/examples/multimodal/image_evals.md> | Método oficial de verificação | Usa modelo de visão como juiz; poucos exemplos | Alta para o método |
| E27 | Ordem: OpenArt recomenda mudança primeiro; OpenAI não fixa; BFL: primeiro o que mais importa | OpenArt, blog; OpenAI, guia de pedidos; BFL, "Building a Good Prompt" | Ordem é variável aberta | Sem teste controlado | Média |
| E28 | GPT-Image-1 obedeceu mais (85,00%) e preservou menos (SSIM 0,5704) que o melhor modelo (0,9585) nas áreas que deviam ficar iguais | Qian et al. (Apple), GIE-Bench, arXiv 2505.11493v3, 25/07/2025, seções 3.5 e 4.2, Tabela 3, <https://arxiv.org/html/2505.11493v3> | Troca medida entre obediência e preservação | Modelo antigo, desligado; edições pontuais; 1.080 pares | Média |
| E29 | O GPT-Image-2.6 Sunburst regenerou o quadro inteiro e reescreveu texto pequeno não pedido | PhotoWorkout, A. De Rosi, 07/11/2026, <https://www.photoworkout.com/?p=223762> | Comportamento do modelo em uso | Um avaliador, 4 fotos, pela API e não pelo OpenArt | Média-baixa como estatística; alta como alerta, por coincidir com os testes da empresa |
| E30 | Recolocar o fundo original sobre a edição reduziu a detecção humana de 63,8% para 56,2% | Nebioglu, Bilgiç, Popescu, arXiv 2602.00192 v2, 04/11/2026, resumo, <https://arxiv.org/abs/2602.00192> | Pixels reais preservados ajudam a não parecer editado | Pré-publicação; só resumo; 153 pessoas; outra arquitetura | Média-baixa |
| E31 | Forçar a área fora da máscara a ficar igual é técnica documentada, com emenda menos natural | Hugging Face, Diffusers v0.43.0, "Inpainting", <https://huggingface.co/docs/diffusers/using-diffusers/inpaint> | Compor de volta é prática conhecida | Refere-se a outra família de modelos | Alta |
| E32 | Com modelos de 2023–2024 e imagens de pessoas, o acerto foi 76% (IA) e 74% (reais); cerca de 72% com 1 segundo | Kamali et al., CHI 2025, arXiv 2502.11989v1, seção 5, <https://arxiv.org/html/2502.11989v1> | O julgamento rápido existe e erra | Só pessoas; lido por extração; participantes voluntários | Alta para o número; baixa para cômodos |
| E33 | Em paisagem, arquitetura e interiores: acerto geral 63,7%; de 86,73% a 29,04% por modelo; pistas contadas; cerca de 41% das fotos reais marcadas como IA (derivado) | Högemann, Betke, Thomas, Frontiers in Artificial Intelligence, 19/11/2025, Resultados 5.1 e 5.2, <https://www.frontiersin.org/articles/10.3389/frai.2025.1707336/full> | Único estudo lido com interiores | 104 alemães; 5 imagens por modelo; não separa interiores; o percentual de falso alarme é conta: 14,78 ÷ 25 | Média; média-baixa para o derivado |
| E34 | Taxonomia de sinais (estilo, função, física) e ressalvas: foto profissional real também parece limpa; sinais nem sempre existem | Kamali et al., arXiv 2406.08651, 12/06/2024, seções 2 a 4, <https://arxiv.org/pdf/2406.08651> | Base da lista de sinais | Exemplos quase todos de pessoas; modelos de 2023–2024 | Alta para a taxonomia; hipótese para cômodos |
| E35 | Geradores de 2023 erravam geometria em interiores de modo mensurável; o olho é pouco sensível a erro sutil de sombra e reflexo | Sarkar et al., CVPR 2024, arXiv 2311.17138, <https://arxiv.org/abs/2311.17138>; Nightingale et al., 2019, <https://link.springer.com/article/10.3758/s13414-019-01773-w>; Farid, 14/09/2023, <https://contentauthenticity.org/blog/photo-forensics-from-lighting-shadows-and-reflections> | Erro grosseiro derruba; erro sutil passa | Modelos de 2023; Nightingale visto só em trecho de busca | Média |
| E36 | Atributos gerais (contraste, brilho, cor) pesam mais na percepção natural que detalhe local; definição de halo | Čadík et al., pré-publicação de 20/12/2007 (Computers & Graphics, 2008), seções 4.5 e 7.3.1, <https://www.cg.tuwien.ac.at/research/publications/2008/CADIK-2008-EHD/CADIK-2008-EHD-Preprint.pdf> | Base para "não levantar todas as sombras" | 20 observadores, 3 cenas, telas de 2007; não é foto de imóvel | Média |
| E37 | Janela "pintada" e sombras levantadas fazem a foto de imóvel parecer falsa | Fstoppers, A. Cooke sobre vídeo de N. Cool, 17/06/2026, <https://fstoppers.com/education/real-estate-photos-look-fake-five-mistakes-quietly-ruining-your-work-903062> | Prática de ofício | Um profissional; sem medição | Média-baixa |
| E38 | Em comida (DALL-E 3): "perfeito demais" como pista relatada; imagens de IA mais brilhantes e com luz mais quente e uniforme (observação dos autores); o rótulo muda a avaliação | Califano e Spence, Food Quality and Preference 116 (2024) 105149, Estudo 2 e Discussão, <https://ora.ox.ac.uk/objects/uuid:59273469-958a-4461-9909-a66232417390> | Sinais e efeito do aviso em comida | Reino Unido; um modelo de 2023; mede "apetitoso", não pedido | Alta para o estudo; média para generalizar |
| E39 | O celular quase não desfoca; redução de ruído forte borra textura; desfoque artificial ignora profundidades | Delbracio et al., "Mobile Computational Photography: A Tour", arXiv 2102.09000, seções 2.3, 3.2 a 3.4 e 4.3, <https://ar5iv.labs.arxiv.org/html/2102.09000> | O que a foto de celular já perdeu | De 2021; lido por extração | Alta para a física |
| E40 | O tom amarelado é documentado para o GPT Image 1 (2025) e relatado como ausente em versões posteriores; no 2.6, pele "um pouco mais quente" | Decrypt, 12/09/2026, <https://decrypt.co/377998/chatgpt-images-2-5-vs-nano-banana-2-review>; PhotoWorkout (E29); medição da Freepik inacessível | Tendências de cor mudam por versão | Um avaliador por fonte; medição original não aberta | Baixa |
| E41 | O Airbnb exige que as fotos representem o espaço com precisão e manda remover conteúdo alterado de forma enganosa | Airbnb, regras básicas para anfitriões, seção de precisão do anúncio, <https://www.airbnb.com/help/article/2895>; redação brasileira citada em `Revisao Cores luz e emoções v1 corrigida.md:92` | Regra de resultado da plataforma-alvo | Lida em parte; a redação detalhada sobre IA vem do parecer e não foi conferida aqui; sem data | Alta para a existência; média para o alcance |
| E42 | O iFood permite imagem gerada ou aprimorada por IA se for fiel ao produto e sinalizada como ilustrativa | Comunicado de 29/01/2026, <https://institucional.ifood.com.br/clientes/foto-com-ia-ifood/>, como citado em `Cores luz e emoções v2.md`, seção 4.9, e no parecer | Regra para cardápio | Não aberta nesta pesquisa; a reportagem buscada deu erro 403; a área autenticada do portal não foi examinada | Média: conferida por outro estudo |
| E43 | Serviços de anúncio dos EUA separam ajuste comum (luz, cor, corte, endireitamento) de imagem alterada (acrescentar, remover, trocar; no Arizona, também arrumar bagunça), com aviso e original ao lado | CRMLS, FAQ, atualizada em 01/12/2026, <https://kb.crmls.org/knowledgebase/digitally-altered-images-faqs/>; ARMLS, Regra 8.23, <https://armls.com/digitally-altered-media>; Canopy MLS, artigo 104, <https://support.canopymls.com/kb/article/104-digital-images-virtual-staging-and-unauthorized-use-of-listing-content> | Padrão do setor | Regras locais dos EUA; não valem no Brasil | Alta para as regras; média para aplicar |
| E44 | Sinais de origem da OpenAI não dizem se nem quanto a imagem foi editada, não guardam o pedido e se perdem em conversão | OpenAI Help, artigo 8912793, <https://help.openai.com/en/articles/8912793>; C2PA, FAQ, 02/09/2025, <https://c2pa.org/faqs/> | O metadado não prova o que mudou | Cobertura varia por caminho; OpenArt não verificado | Alta |
| E45 | Levar só luz e cor largas para a original manteve o detalhe fino (SSIM 0,998 contra 0,869 da saída alinhada) | Teste próprio de 26/12/2026 sobre `docs/testes/2026-12-23-r6-1-areia.jpg`; roteiro em `fluxos_fieis_e_conferencia.md`, final | Viabilidade do híbrido | Uma imagem; "saída" simulada por cálculo; deformação igual no quadro todo; roteiro não guardado no repositório | Baixa-média |
| E46 | Mapa automático de bordas achou o objeto alterado, perdeu o objeto novo liso e deu 3 falsos alarmes em 5 | Mesmo teste próprio | Mapa orienta, não decide | Um caso sintético | Baixa-média |
| E47 | Preservação se mede só na região que devia ficar igual, depois de alinhar; não há limite publicado de aprovação; medidas de pixel não percebem troca de texto ou textura | GIE-Bench (E28); PIE-Bench, <https://github.com/cure-lab/PnPInversion>; Zhang et al., LPIPS, <https://arxiv.org/abs/1801.03924>; Ren et al., arXiv 2507.14367v2, <https://arxiv.org/html/2507.14367v2> | Limites das medidas | Vários lidos só em resumo | Média-alta |
| E48 | Ampliadores generativos "adicionam detalhe novo"; para exatidão, o fabricante indica os modelos não generativos | Topaz Labs, <https://docs.topazlabs.com/topaz-gigapixel/enhancements/ai-models/generative-models> | Risco de ampliar depois | "Não generativo" é termo comercial | Alta para a declaração |

### 5.4 Cálculos para conferir

- Falso alarme em fotos reais (E33): 14,78 acertos ÷ 25 fotos reais = 59,1% de acerto; 100% − 59,1% = 40,9%. Consistência: média dos cinco modelos (68,19%) e das reais (59,12%) = 63,66%, compatível com os 63,7% publicados.
- Híbrido do teste próprio (E45): híbrido = original + [borrão da saída alinhada − borrão da original], nos três canais do espaço de cor Lab, com borrão gaussiano de sigma 25. Detalhe fino comparado por SSIM da imagem menos o seu borrão de sigma 3.
- Tamanho dos pedidos (E03): contagem de palavras da saída de `gerar.py`, sem a primeira linha (instrução ao Codex).

---

## 6. Nota ao revisor

**Versão e data.** Versão 1.0, de 26/12/2026. Primeira versão. Não passou por leitura independente.

**Materiais examinados.** As quatro notas de pesquisa da pasta `research_notes/Imagem realista sem cara de IA/` (íntegra); o roteiro do pesquisador (íntegra); `PADRAO.md` e `pedido-fixo.txt` do Padrão 02 (íntegra); os últimos registros de `DECISOES.md`; partes de `Cores luz e emoções v2.md`; títulos de `Revisao Cores luz e emoções v1 corrigida.md`. A tabela da seção 5.1 detalha.

**O que foi aprendido com o parecer anterior e aplicado aqui.**
- Termos medidos definidos uma vez (fidelidade, cara de IA, SSIM, máscara, composição).
- Cada número com o que foi contado, país, ano, versão do modelo e resultado medido.
- Versões de modelo mantidas separadas: GPT-Image-1 (2025), 2.5 e 2.6 (2026) não foram misturados.
- Nenhum percentual apresentado como promessa de resultado comercial.
- Grau de leitura declarado por fonte.
- Luz do ambiente e aparência do arquivo tratadas como coisas diferentes, com remissão ao estudo de cores.

**Partes não verificadas.**
- Nenhuma página externa foi aberta na redação. Os números de Kamali et al. (2025), Högemann et al. (2025), Sarkar et al. (2024), GIE-Bench e PhotoWorkout vieram de ferramenta de extração.
- O percentual de fotos reais marcadas como IA é conta derivada, não frase do artigo.
- As notas registram uma dúvida não resolvida em Kamali et al. (2025): médias de 64 a 65% "com pelo menos um artefato" que não fecham com os 76% gerais. Este relatório não usa esses números.
- A redação brasileira detalhada da regra do Airbnb sobre IA e o comunicado do iFood não foram abertos nesta pesquisa.
- O valor de `complexity` que o OpenArt envia é desconhecido.
- Não se verificou se o Image Editor do OpenArt aceita a original em 2k, nem se o OpenArt oferece modelos com máscara rígida.
- Nenhuma imagem do projeto foi aberta. A lista da seção 4.1 e a rotina da seção 4.4 não foram aplicadas a nenhuma imagem real.
- O teste do híbrido é sintético. O roteiro foi executado em pasta temporária e não está no repositório.
- Os métodos de medição do projeto (desvio em pixels, claridade, saturação) não têm script guardado; só os números.

**Limitações.**
- Não existe, entre as fontes lidas, estudo de percepção com interiores editados por IA a partir de foto real, nem medição de preservação do GPT Image 2.6.
- Quase toda a evidência interna é de uma amostra por condição, julgada por uma pessoa (o dono) e conferida pelo assistente.
- Não há fonte brasileira sobre percepção de hóspedes ou clientes.
- Não foi pesquisada a exigência da lei de proteção de dados para guarda de fotos de imóveis de terceiros.
- Não se buscou em bases pagas.
- As tendências dos modelos mudam por versão. Tudo o que se diz do 2.6 vale para dezembro de 2026.

**Achados nos arquivos do projeto, não alterados por este estudo.**
- `docs/PROXIMA_SESSAO.md` tem no título a data 23/12/2026 e no texto fatos até 25/12/2026.
- `padroes/02-interiores-realismo/gerar.py` descreve a geração "no ChatGPT, pelo Codex", e o gerador em uso é o OpenArt.
- O texto que gerou o quarto final tinha "and the wardrobe" na linha da câmera; o arquivo guardado não tem.
- O Padrão 01 ainda traz a linha "gerar de novo da original" em caso de erro, anterior à ordem de não refazer. Vale o Padrão 02.
- Quatro dos 45 critérios de realismo (32, 37, 42 e 43) não têm destino declarado no Padrão 02. Os de número 42 e 43 tratam de exposição e balanço de branco.

**Decisões pendentes, todas do dono.**

| Nº | Decisão | Por que importa |
|---|---|---|
| 1 | Como ler a regra "a IA não refaz a imagem inteira" diante de um gerador que redesenha todos os pixels | É a tensão central deste estudo (seção 3.11, linha 1) |
| 2 | Autorizar ou não o teste T1 (composição com um par real, sem gerar imagem) | Decide se a opção de devolver pixels originais merece virar proposta de padrão novo |
| 3 | Autorizar ou não testes com geração (T4 a T12), e quantas imagens | A ordem "está fazendo muitas imagens" vale; sem esses testes, as dúvidas sobre o texto continuam |
| 4 | Decoração solta na foto publicada: confirmar ou não a proposta de 23/12/2026 (o anfitrião ter os objetos; antes disso, imagem como proposta de decoração) | Ponto mais sensível diante das regras de anúncio |
| 5 | Dizer ou não ao cliente, por escrito, o que foi acrescentado, retirado ou trocado por edição | Base para ele decidir o que publicar |
| 6 | Pé do guarda-roupa: o que significam "arredondado" e "reto" nos dois registros | Os arquivos não conciliam a escolha com a regra de manter os móveis iguais |
| 7 | Linha "Correct only the tilt" do Padrão 02 diante da recusa da correção de distorção | Confirmar que a recusa foi só da correção prévia por cálculo |
| 8 | Letras inventadas em marcas: manter caso a caso ou tratar pela composição da região original | Texto inventado é sinal conhecido de IA |
| 9 | Branco neutro sem referência: pedir ao cliente uma referência ou validação, ou assumir que é escolha de gosto | Liga-se à recomendação R3 do estudo de cores |
| 10 | Experimentar ou não outra ferramenta (Image Editor do OpenArt; modelo com máscara rígida) para a versão completa | Troca de ferramenta |
| 11 | Adotar ou não a ficha de registro por trabalho no Drive | Prova do que foi alterado |
| 12 | Aviso de imagem ilustrativa no iFood | Já listada no estudo de cores |

**Conclusões que mais merecem contestação, e o que mudaria se estivessem erradas.**

| Conclusão desta versão | Por que pode estar errada | O que mudaria |
|---|---|---|
| O gerador em uso refaz a imagem inteira e a deriva de detalhes é comportamento normal | A base é a declaração do fabricante, um avaliador com 4 fotos, uma medição de versão antiga e poucas amostras da empresa. A versão 2.6 pode preservar muito mais do que isso sugere | Se uma medição mostrar preservação alta em cômodos, a composição perde urgência e a conferência pode ser mais leve |
| Os quatro grupos de sinais (textura, cor, luz, detalhe sem lógica) são o que faz um cômodo parecer IA | Vêm de um estudo pequeno que mistura interiores com paisagem, e de pistas relatadas, não de pistas que acertam | A lista da seção 4.1 teria itens inúteis e poderia faltar o sinal que mais pesa. O teste T0 e uma pergunta cega a pessoas de fora mostrariam |
| O risco está no número de operações, não no número de palavras | O estudo é de 2025, com outros modelos. A falta de alerta nos guias não prova que tamanho não importa | Se o tamanho pesar, o campo de realismo de 200 a 260 palavras seria candidato a encurtar; o teste T7 daria indício |
| Pedido único é melhor que cadeia de edições | Um só estudo controlado, sem GPT Image 2.x. A "edição estável em turnos" da OpenAI reenvia a original como contexto e não foi comparada | A regra de nunca partir de imagem de IA teria um custo de qualidade que hoje parece não ter |
| Devolver pixels originais é a alavanca mais forte | Só foi visto em teste sintético. Com saída real, formas redesenhadas podem gerar halos e a emenda pode ser pior que o defeito | O caminho voltaria a ser texto e conferência, ou modelo com máscara rígida para mudanças locais |
| A decoração digital é tratada pelo setor como imagem alterada | As regras lidas são de três serviços dos EUA. O Airbnb no Brasil pode ler de modo mais permissivo ou mais rígido | Se mais permissivo, a versão completa poderia ser publicada sem a condição dos objetos reais. Se mais rígido, nem a arrumação por edição seria segura |
| Pedir grão e vocabulário de render pode puxar para aparência artificial | É hipótese sem teste. O campo de realismo pode ser justamente o que segura a naturalidade | Os testes T6 e T7 mostrariam; se o campo ajuda, ele fica como está |
| Com uma imagem por pedido, parte das imagens sairá com defeito | Não há taxa medida. Com inventário bem feito, a taxa pode ser baixa | O registro T3b daria o número real em 20 ou 30 entregas, sem gerar nada a mais |
| "Não parecer IA" tem valor comercial | Medido só em comida, no Reino Unido, com um modelo antigo, como opinião | Em hospedagem o efeito pode ser nulo. A fidelidade continuaria obrigatória pelas regras de plataforma, com ou sem esse efeito |
