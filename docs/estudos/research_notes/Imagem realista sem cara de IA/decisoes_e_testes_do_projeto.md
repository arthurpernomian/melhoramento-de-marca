# Imagem realista sem cara de IA · decisões, métodos e testes já registrados no projeto (evidência interna)

Notas de pesquisa feitas em 25/12/2026, só com os arquivos do repositório. Nenhuma imagem foi aberta nem gerada. Nenhum arquivo foi alterado.

**Como ler as etiquetas**

- **[DECISÃO DO DONO]**: palavras do dono, com data e arquivo.
- **[TEXTO EM USO]**: regra, receita ou texto de pedido que está escrito nos arquivos do método.
- **[RESULTADO DE TESTE]**: o que o arquivo registra que saiu de uma geração ou medição. Quase todos os testes têm **uma amostra por condição**; os próprios arquivos chamam isso de "indício".
- **[INTERPRETAÇÃO DO ASSISTENTE]**: diagnóstico, explicação ou regra prática escrita pelo assistente nos arquivos, sem medição própria.
- **[SUSPEITA NÃO TESTADA]**: ideia registrada (ou levantada no pedido desta pesquisa) que nenhum teste verificou.
- **[PROPOSTA AGUARDANDO]**: proposta escrita, sem aprovação do dono.

**Como ler as fontes**: `arquivo:linha`, a partir da raiz do repositório. "P02" = `padroes/02-interiores-realismo`. "P01" = `padroes/01-interiores-natural`. "Revisão" = `docs/estudos/reports/Revisao Cores luz e emoções v1 corrigida.md`. "Cores v2" = `docs/estudos/reports/Cores luz e emoções v2.md`.

**Dados pessoais**: nome, e-mail, endereço e link de anúncio foram deixados de fora de propósito.

---

## 1. Quais regras são fixas (palavras do dono, data)

### Takeaway
O dono fixou, entre 23 e 25/12/2026, um conjunto de regras que limita o que a IA pode fazer: a foto original é sempre a base, a IA não refaz a imagem inteira, só entra decoração solta, nada de texto ou flor, uma imagem por pedido, pedido em inglês americano, comparação lado a lado e "sempre a verdade". Duas regras mudaram no caminho (de "não acrescentar nada" para "objetos que agregam"; de "refazer até duas vezes" para "não refazer") e uma correção técnica foi recusada (endireitar a foto antes de gerar).

### Cited Findings

**A. O que a foto tem de parecer**

- **[DECISÃO DO DONO] 23/12/2026, foto não pode parecer IA:** "as fotos de IA parece que tem um aspecto não natural. parece que ela reformula totalmente a imagem ou rosto da pessoa. isso eu não quero que aconteça. eu quero que pareca uma imagem tirada por uma câmera profissional e por um fotografo profissional" — `DECISOES.md:36-37`. Virou regra: "A foto real é a base; a IA não refaz a imagem inteira nem rosto de pessoa." — `CLAUDE.md:21-22`.
- **[DECISÃO DO DONO] 23/12/2026, direção das fotos:** "Eu quero que voce entenda como passar sentimento através de uma imagem usando angulo, luz, sombra. quero que passe uma imagem de luxo e minimalismo sem alterar as características originais do imóvel" — `DECISOES.md:34-35`; regra em `CLAUDE.md:19-20`.
- **[DECISÃO DO DONO] 23/12/2026, não alterar objetos:** "Eu não quero que vc simplesmente melhore a foto. [...] Não quero que você altere os objetos e caracteristica originais, mas quero que voce coloque perspectivas diferentes" — `DECISOES.md:26-28`.
- **[DECISÃO DO DONO] 23/12/2026, sem texto:** "quando você for gerar uma imagem para o cliente, nunca coloque texto na imagem. o texto é para o site." — `DECISOES.md:33`; regra em `CLAUDE.md:18` ("nem título, preço, logo ou etiqueta").
- **[DECISÃO DO DONO] 24/12/2026, sempre a verdade:** "Eu nunca quero que você concorde comigo se for para me agradar. quero sempre a verdade" — `DECISOES.md:66`; regra em `CLAUDE.md:30-31` ("Conferir antes de concordar; dizer defeitos e discordâncias com clareza").

**B. Objetos: o que pode entrar e o que não pode mudar**

- **[DECISÃO DO DONO] 23/12/2026, objetos que agregam (muda a regra anterior de não acrescentar nada):** "O que eu gostei no teste da open art foi que ele adicionou a coberta na ponta da cama. eu gosto de objetos que agreguem a imagem, mas que não deixe mude características da imagem original. o que eu não quero é fazer uma imagem que não é a mesma que a realidade, mas esses objetos, corbertores estratégicos, um tapete, um vasinho, um travesseiro, almofada, fronha, testar conjunto de cama de cores diferentes..." — `DECISOES.md:45-48`. Regra: decoração solta pode entrar (manta, almofada, fronha, roupa de cama de outra cor, tapete, vaso), "desde que não mude o imóvel nem os móveis" — `CLAUDE.md:23-25`.
- **[DECISÃO DO DONO] 23/12/2026, sem flor:** "a 4, mas não coloque flor no vasinho. deixe um vasinhpo simples ou um livro." — `DECISOES.md:49`.
- **[DECISÃO DO DONO] 24/12/2026, segunda opção, mais simples:** "gostei da versão 1 também. Que é mais simples. Deixe a versão 1 como opção para ser usada também" — `DECISOES.md:50`.
- **[DECISÃO DO DONO] 24/12/2026, duas versões e móveis soltos:** "Os elementos que tem na imagem e que são simples como banco, você pode mudar o lugar deles na foto reformada. [...] Crie duas versões de imagens, uma mais simples sem colocar ou colocando minimamente obejetos novos; no mesmo padrão da imagem 1 que você tinha me gerado lá em cima" — `DECISOES.md:53-56`; regra em `CLAUDE.md:26-27`.
- **[DECISÃO DO DONO] 24/12/2026, pé do armário:** "não quero o pé do armário arrendondado." — `DECISOES.md:67`. Contexto registrado em outro arquivo: no teste com a foto endireitada, "pés do guarda-roupa saíram quadrados (na foto são cilíndricos). O usuário escolheu ficar com o pé reto." — `docs/geradores.md:52`. (Ver a lacuna no fim desta seção.)
- **[DECISÃO DO DONO] 24/12/2026, marca do forno:** "deixe o forno com as letras inventadas." — `DECISOES.md:66`; repetido em `P02/PADRAO.md:30`.

**C. Como gerar**

- **[DECISÃO DO DONO] 24/12/2026, sempre a foto original:** "Quando você gerar uma imagem. sempre use a imagem inicial como referencia. Eu não tenho certeza, mas parece que voce usou a imagem criada com IA e usou ela como base para criar a outra imagem. nunca faça isso" — `DECISOES.md:65`. Conferência registrada no mesmo item: "da rodada 8 em diante (Padrão 01 incluído) tudo partiu da original; a segunda passada sobre imagem de IA só aconteceu na rodada 7, em cozinha e jantar." Regra: `CLAUDE.md:35-36`.
- **[DECISÃO DO DONO] 24/12/2026, imagem com erro (regra depois substituída):** "Se você notar que algum bug aconteceu, gere a imagem novamente no máximo duas vezes e concerte. se o bug persistir ou aparecerem outros, me mande mesmo assim para eu ver o que eu faço" — `DECISOES.md:64`.
- **[DECISÃO DO DONO] 24/12/2026, uma imagem por pedido (substitui a anterior):** "Sempre mande as comparações para mim lado a lado. [...] Não quero mais que você gere duas imagens corrigindo os bugs. só me mande a imagem que você gerar. está fazendo muitas imagens" — `DECISOES.md:67`; regras em `CLAUDE.md:37` e `CLAUDE.md:39`; no método: "Erro: não refazer. Mandar a imagem que saiu, dizendo qual é o defeito" — `P02/PADRAO.md:19`.
- **[DECISÃO DO DONO] 24/12/2026, idioma:** "Quero que você sempre use o ingles americano na geração de imagens" — `DECISOES.md:62`; regra em `CLAUDE.md:33-34` ("em qualquer gerador"; conversa e documentos seguem em português).
- **[DECISÃO DO DONO] 24/12/2026, distorção:** "não inclua a correção de distorção no método" — `DECISOES.md:68`. O contexto veio na frase anterior do dono: "as fotos que voce está usando para recriar são tiradas pelo celular e essas imagens acabam saindo um pouco distorcidas. antes da gente testar tirar a distorcão das imagens de referencia, adicione os estudos de realismo no nosso método" — `DECISOES.md:66`. Estado: "recusada pelo usuário em 24/12/2026: não usar. A foto original entra no gerador sem correção." — `docs/PROXIMA_SESSAO.md:4`.
- **[DECISÃO DO DONO] 24/12/2026, estudos de realismo no método:** "adicione os estudos de realismo no nosso método" — `DECISOES.md:66`, `CLAUDE.md:28`, `P02/PADRAO.md:3`. Antes, como teste: "acresente esses estudos na feração de imagens e gere as mesmas imagens da cozinha e quarto usando eles. não é para salvar esses estudos ainda. é um teste" — `DECISOES.md:63`.
- **[DECISÃO DO DONO] 24/12/2026, Padrão 01 aprovado:** "Salve esse como o nosso primeiro padrão de montagem. Salve o passo a passo que usamos para chegarmos nesse resultado. Não quero que ele se perca ou fique diferente com o passar do tempo." — `DECISOES.md:57-58`, `P01/PADRAO.md:3-4`.
- **[DECISÃO DO DONO] 24/12/2026, gerador:** "usa a open art por enquanto. o que eu gostei da open art é a iluminação que não estão vibrantes e parecendo estouradas. no gpt a diferença é pouca da cor, mas tem um pouco de diferença. No futuro nós vamos usar o gpt então corrija isso" — `DECISOES.md:61`, `docs/geradores.md:5-6`. Substitui "Seguir com o ChatGPT" (23/12/2026, `DECISOES.md:44`).

**D. Métodos reprovados pelo dono**

- **[DECISÃO DO DONO] 23/12/2026, primeiras imagens:** "As imagens que você criou estão pessimas. só a primeira estava decente." — `DECISOES.md:29`.
- **[DECISÃO DO DONO] 23/12/2026, tratamento por código (rodada 4):** "está horrivel. parece uma foto amadora. péssimo. descarte esse jeito que voce acabou de fazer." — `DECISOES.md:38-39`.
- **[DECISÃO DO DONO] 24/12/2026, cozinha da rodada 7:** "Não gostei da imagem 2 cozinha final. está com um aspecto de falso, não sei te falar exatamente o que é que da esse aspecto." — `DECISOES.md:53-54`.
- **[DECISÃO DO DONO] 24/12/2026, comparação entre a cozinha com bug e a corrigida:** "A imagem com bug, tirando esse defeito, parece um pouco melhor que a outra. A diferença parece minima para mim." — `DECISOES.md:66`.

**E. Regras de guarda do padrão**

- **[TEXTO EM USO]** "Padrão aprovado não se edita. Mudança pedida pelo usuário vira pasta nova"; "Só o usuário aprova um padrão"; conferir `TRAVA.sha256` antes de usar; "Se o gerador mudar e o resultado sair diferente, refazer um exemplo conhecido e comparar antes de atender cliente." — `padroes/README.md:9-15`. (Conferido nesta pesquisa: `sha256sum -c TRAVA.sha256` deu OK em todos os arquivos das três pastas de padrão.)
- **[TEXTO EM USO]** O pedido deste estudo, nas palavras do dono (25/12/2026): "Outro estudo sobre tratamento de imagem que não fique com cara de IA e pareca natural e realista. como preservar os objetos originais da imagem referencia. como montar um prompt para uma IA geradora de imagem. Aqui a gente já teve algumas conversas e decisões de como preservar esse aspecto realista e humano na imagem em vez do aspecto de IA. Use isso e vá além." — `DECISOES.md:72`.

### Inferences
- A ordem dos fatos mostra que o dono trocou "corrigir gerando de novo" por "ver o defeito e decidir ele mesmo" por causa de **quantidade de imagens** ("está fazendo muitas imagens"), não por um resultado de qualidade registrado. [interpretação desta pesquisa]
- "Sem texto na imagem" e "deixe o forno com as letras inventadas" convivem: a primeira regra fala de texto **acrescentado** (título, preço, logo); a segunda aceita, por ordem do dono, um defeito de texto que o gerador criou num objeto que já existia. O arquivo não registra o motivo do dono. [interpretação desta pesquisa]

### Gaps
- **Pé do guarda-roupa: registro ambíguo.** `DECISOES.md:67` diz "não quero o pé do armário arrendondado"; `docs/geradores.md:52` diz que na foto original os pés são cilíndricos, que no teste saíram quadrados e que "o usuário escolheu ficar com o pé reto". Os arquivos não explicam se "arredondado" e "reto" falam do formato do pé ou da posição dele, nem conciliam essa escolha com a regra de manter os móveis iguais à original. O exemplo do quarto no P02 não descreve o formato dos pés (só pede sombra de contato nos "wardrobe feet", `P02/exemplos/quarto-simples.json:6`). Não inventar uma leitura: perguntar ao dono.
- **Duas propostas do `CLAUDE.md` seguem sem ok do dono** (`CLAUDE.md:46-50`, `docs/PROXIMA_SESSAO.md:27`): "Melhorar sem inventar"; autorização do dono do anúncio antes de publicar; e "Decoração na foto publicada: o anfitrião precisa ter os objetos no quarto antes de publicar. Enquanto não tiver, a imagem é proposta de decoração."
- O `P01/PADRAO.md:20` ainda diz "Se houver erro: detalhar melhor aquele item na lista de fixos e gerar de novo da original". Essa linha é do padrão travado e é anterior à ordem de não refazer; o P02 (`PADRAO.md:19`) é o que vale hoje.
- `docs/PROXIMA_SESSAO.md:1` tem o título "Estado do projeto (23/12/2026)", mas o texto traz fatos de 24 e 25/12/2026. A data do título está desatualizada.

---

## 2. Qual gerador e quais parâmetros estão em uso; que alternativas foram testadas

### Takeaway
Em uso desde 24/12/2026: OpenArt, modelo GPT Image 2.6 Sunburst, modo imagem-para-imagem, só a foto original como referência, 2k, qualidade média, uma imagem. O gerador do ChatGPT (via Codex) foi o primeiro oficial e está reservado "para o futuro". A diferença que levou à troca foi de luz e cor: o dono achou o OpenArt menos "vibrante" e "estourado"; a medição registrada diz que nenhuma versão tinha branco estourado de fato.

### Cited Findings

**Em uso**
- **[TEXTO EM USO]** "Modelo `gpt-image-2-6-sunburst`, `image2image`, foto original como única referência, 2k, qualidade média, PNG, `autoEnhancePrompt` desligado, uma imagem." — `docs/geradores.md:8`.
- **[TEXTO EM USO]** O texto enviado é a saída de `python3 gerar.py comodo.json | tail -n +3` dentro da pasta do P02, "sem mudar nada" — `docs/geradores.md:9`. O `tail -n +3` tira a primeira linha (instrução ao Codex) e a linha em branco.
- **[RESULTADO DE TESTE]** Tamanhos que saíram no OpenArt a 2k: cozinha 1792 x 1344 e quarto 1344 x 1792 — `docs/metodo-verti/rodada-9-padrao-01-no-openart.md:6-7`. Na rodada 5 (pedido 3:2) o mesmo modelo deu 2016 x 1344 — `docs/metodo-verti/rodada-5.md:32`.
- **[RESULTADO DE TESTE]** Custo: "80 créditos em duas imagens (a tabela indicava 34 cada)" — `docs/geradores.md:10`; 118 créditos em três imagens no teste com realismo — `docs/geradores.md:40`; 122 créditos nas 3 primeiras do teste de endireitar — `docs/geradores.md:53`.
- **[TEXTO EM USO]** Proporção: os arquivos não registram um parâmetro de proporção no OpenArt para o P02. O que existe é a frase do próprio pedido: "A single image, in the same aspect ratio and orientation as the attached photo." — `P02/pedido-fixo.txt:17`.

**ChatGPT pelo Codex (primeiro gerador; hoje "para o futuro")**
- **[TEXTO EM USO]** "gerador de imagens do ChatGPT (plano do usuário), chamado pelo Codex. Recebe fotos + um pedido em texto e devolve uma imagem **nova**, de cerca de 1536 x 1024." — `docs/metodo-verti/historico-rodadas-1-a-4.md:3-4`. "A versão do gerador não é exibida pela ferramenta." — `docs/metodo-verti/rodada-5.md:4`. Com fotos reais saiu na proporção da original, 1448 x 1086 ou 1086 x 1448 — `docs/metodo-verti/rodada-7-fotos-reais.md:6`.
- **[TEXTO EM USO]** O `gerar.py` chama `codex exec ... -i foto -` e tenta uma segunda vez **só quando o Codex encerra sem gerar arquivo** ("às vezes o Codex encerra sem gerar; tenta mais uma vez"); não sobrescreve imagem pronta — `P02/gerar.py:25-42` (igual ao do P01, salvo o campo `realismo`).

**Comparações registradas**

| Teste | O que foi igual | O que saiu | Fonte |
|---|---|---|---|
| Rodada 5, 23/12: mesmo pedido B, mesma base fictícia e mesma referência, uma amostra por modelo, 3:2 | ChatGPT (1536 x 1024) | "segue a escolhida" | `rodada-5.md:29` |
| idem | FLUX 3.1 (1k, quality, 1248 x 832) | "cama, móveis e janela iguais; parede e cortina acinzentaram, madeira puxou para o vinho" | `rodada-5.md:30` |
| idem | Nano Banana 3 (1K, 1248 x 832) | "**reprovada**: inventou manta e colcha, mudou o travesseiro esquerdo; continua amarelada" | `rodada-5.md:31` |
| idem | GPT Image 2.6 Sunburst (2k, medium, 2016 x 1344) | "**reprovada**: inventou manta e colcha dobrada; luz e cor boas" | `rodada-5.md:32` |
| Rodada 9, 24/12: Padrão 01 sem alteração, só a foto original, uma amostra por foto | GPT Image 2.6 Sunburst no OpenArt | Cozinha: "fiel, bancos juntos, luz de noite mantida. Falha: sobrou um resto escuro da lixeira atrás dos bancos." Quarto: "fiel; madeira mais próxima da original e manta com dobras mais naturais que na versão do ChatGPT." | `rodada-9-padrao-01-no-openart.md:6-7` |

- **[RESULTADO DE TESTE]** "As três mantiveram a câmera (desvio mediano de 0,8 a 1,4 px). Uma amostra por modelo é indício, não prova." — `docs/metodo-verti/rodada-5.md:34`.
- **[INTERPRETAÇÃO DO ASSISTENTE]** Na rodada 5 o GPT Image 2.6 inventou manta e colcha; na rodada 9, com o Padrão 01, não inventou objeto: "Indício de que o pedido pesou muito, mas mudaram também a foto e a referência, e foi uma amostra por foto." — `rodada-9-padrao-01-no-openart.md:8-9`.
- **[INTERPRETAÇÃO DO ASSISTENTE]** Vantagem do OpenArt registrada: "versão do modelo conhecida e imagem maior. Custo: créditos do OpenArt." — `rodada-9-padrao-01-no-openart.md:10`.

**Luz e cor: ChatGPT contra OpenArt (medido)**
- **[RESULTADO DE TESTE]** Claridade L (0 a 100), duas fotos, duas amostras novas de cada — `docs/geradores.md:20-27`:

| Área | ChatGPT antes | OpenArt | ChatGPT ajustado |
|---|---|---|---|
| Azulejo | 82 | 80 | 78 e 79 |
| Geladeira | 78 | 75 | 71 e 73 |
| Lençol | 80 | 79 | 73 e 74 |
| Armário do quarto, tom amarelo (b) | 15,0 | 19,2 | 20,3 e 19,9 |

- **[RESULTADO DE TESTE]** "Nenhuma versão tinha branco estourado de fato; a diferença era branco um pouco mais claro, com leve rosa, e madeira mais fria no quarto." — `docs/geradores.md:29`. (Isso qualifica a fala do dono sobre luz "estourada": a impressão dele é registrada; a medição não achou estouro.)
- **[RESULTADO DE TESTE]** "Com o ajuste, os brancos ficaram um pouco mais escuros que os do OpenArt. Se parecer apagado, tirar 'um pouco mais baixo que o normal'." — `docs/geradores.md:30`.
- **[RESULTADO DE TESTE]** Falhas nas amostras do ChatGPT ajustado: "uma cozinha perdeu a faixa de comando acima da porta do forno; um quarto ficou com o guarda-roupa inclinado; a manta ganhou franja." — `docs/geradores.md:31-32`.
- **[PROPOSTA AGUARDANDO]** Parágrafo de exposição e cor só para o ChatGPT, a pôr entre "Light" e "Camera", "**Aguarda aprovação do usuário** nas imagens de teste" — `docs/geradores.md:14`. Texto literal (`docs/geradores.md:16`):

  > Exposure and color: expose for the light areas, slightly lower than normal, with a calm look. Walls, tiles, refrigerator, and sheets are neutral whites, with no pink, lilac, or blue, in very light gray with smooth tonal transitions, never pure white and never a flat uniform patch. Strong highlights only in the lamp or window reflection, when they already exist in the photo. Wood in the golden brown of the original photo, neither reddish nor grayish. Low saturation and soft shadows with detail.

- **[SUSPEITA NÃO TESTADA]** "Traduzido do texto testado em português; a versão em inglês deste parágrafo ainda não foi testada." — `docs/geradores.md:18`.

**Padrão 01 em inglês (tradução)**
- **[RESULTADO DE TESTE]** No ChatGPT, uma amostra de cozinha simples e uma de quarto simples: "mesmo estilo. Conferir sempre: a cozinha perdeu a faixa de comando do forno e teve a marca do forno alterada; a manta ganhou franja." — `padroes/01-interiores-natural-en/LEIA.md:8-9`.
- **[SUSPEITA NÃO TESTADA]** "Os outros cinco exemplos foram traduzidos, mas ainda não gerados. Ainda não testado no OpenArt." — `padroes/01-interiores-natural-en/LEIA.md:9`.

### Inferences
- A troca de gerador se apoia em gosto do dono mais uma medição pequena (duas fotos). A medição mostra diferenças de 2 a 3 pontos de claridade nos brancos e madeira mais fria no ChatGPT; não mostra estouro. [interpretação desta pesquisa, a partir de `docs/geradores.md:20-30`]
- Nenhum teste isola "português contra inglês" nem "ChatGPT contra OpenArt" com o mesmo texto do P02 e várias amostras. As diferenças atribuídas a idioma ou gerador podem ser variação de amostra. [interpretação desta pesquisa]

### Gaps
- Não há registro de semente, de parâmetro de proporção nem de nível de "fidelidade à entrada" no OpenArt.
- A versão do gerador do ChatGPT é desconhecida (`rodada-5.md:4`).
- `P02/gerar.py:2` ainda descreve a geração "no ChatGPT, pelo Codex", embora o gerador em uso seja o OpenArt; o caminho real hoje é copiar o texto com `tail -n +3` (`docs/geradores.md:9`).

---

## 3. Como o pedido (prompt) é montado e que partes tentam preservar os objetos

### Takeaway
O pedido do Padrão 02 tem um texto fixo em inglês com cinco campos variáveis por cômodo. A preservação dos objetos depende quase toda do campo "Keep identical" (inventário com quantidade, cor e desenho, mais o detalhe do que o gerador costuma trocar), reforçado por três frases de proibição, pela linha da câmera e pelo bloco final de realismo. O campo `realismo` (cerca de 200 a 260 palavras) descreve luz, sombras, reflexos, peso, forma e superfície.

### Cited Findings

**Estrutura (ordem em que o texto sai)** — `P02/pedido-fixo.txt:1-17`, montado por `P02/gerar.py:14-22`:

| # | Bloco | Fixo ou variável | Função | Tenta preservar objetos? |
|---|---|---|---|---|
| 0 | "Use only the built-in image_gen tool [...] once [...]" | fixo, só para o Codex; sai no OpenArt | manda gerar uma vez e salvar sem alterar | não |
| 1 | "Edit the attached photo [...] same photo, taken on the same day by an interior photographer, after someone tidied the room. The guest will compare the image with the actual place." | fixo | define a tarefa como edição da mesma foto e avisa que haverá comparação com o lugar | sim, pelo enquadramento da tarefa |
| 2 | "Keep identical: {fixos} Do not renovate, do not swap materials, and do not change the size of the room." | campo `fixos` + três proibições fixas | inventário do que não muda | **principal** |
| 3 | "Tidying: {arrumacao}" | campo | o que sai, o que se ajeita, que móvel solto muda de lugar | sim: diz a contagem ("exactly two stools [...] never three") |
| 4 | "New objects, only these: {objetos}" | campo | lista fechada do que entra ("none" na cozinha simples) | sim: limita invenção |
| 5 | "Light: {luz}" | campo que aponta para um de três textos de `luz.json` (`lampada`, `janela`, `ambiente`) | manter a luz real; noite continua noite | sim: reflexos e janela escura |
| 6 | `{realismo}` ("Light and materials, so that highlights, shadows, and shapes describe the same space. Source [...] Shadows [...] Reflections by material [...] Weight [...] Form [...] Surface [...]") | campo, novo no P02 | os estudos de realismo aplicados ao cômodo | em parte: "Form" (prumo, espessura), "Surface" ("signs of use only where the original photo already shows them") |
| 7 | "Camera: same viewpoint and same framing. Correct only the tilt, keeping the vertical lines of the architecture straight." | fixo | trava a câmera; corrige só a inclinação | sim |
| 8 | "Realism: preserve the irregularities of the real photo [...] No added text, no flowers, and no people. A single image, in the same aspect ratio and orientation as the attached photo." | fixo | irregularidades, cor contida, nitidez, proibições | sim |

- **[TEXTO EM USO]** Os três textos de luz (`P02/luz.json:2-4`, idênticos aos do P01 em inglês):
  - `lampada`: "the same as in the photo, from the ceiling lamp, but with neutral white and no bluish cast. Keep the soft lamp reflections on the glossy tiles, the dark nighttime window, and the natural light falloff toward the corners and under the cabinet. Do not turn it into daylight."
  - `janela`: "natural, coming from the same window or direction already seen in the photo, with the same falloff toward the corners and the same shadows. Correct the color cast and recover a little detail in the dark areas, without brightening everything evenly."
  - `ambiente`: "the same as in the photo, with neutral white and no greenish or bluish cast, with the same direction, the same reflections on the tabletop, and the same falloff toward the corners."
- **[TEXTO EM USO]** Como escrever o campo `realismo`, "em inglês, nesta ordem": *Source* (critérios 1 a 5); *Shadows* (6 a 10); *Reflections by material*, "um a um, do mais polido ao mais fosco" (11 a 15, 28, 31); *Weight*, "só com tecido, travesseiro ou manta" (25, 35); *Form* (21 a 24); *Surface*, "desgaste só onde a foto já mostra" (26 a 30); cor rebatida, foco e grão (36, 41, 44) — `P02/PADRAO.md:8-15`. "Usar só o que existe no cômodo." — `P02/PADRAO.md:7`.
- **[TEXTO EM USO]** "Fixos com quantidade exata ('exactly two stools, never three') e detalhe do que a IA costuma trocar: azulejo, painéis da janela, pés de mesa, forno." — `P02/PADRAO.md:16`.
- **[TEXTO EM USO]** Critérios que ficam de fora em cômodo sem isso: "vidro colorido, cáustica, líquido, condensação, vapor, movimento e névoa (16 a 20, 33, 34, 38 a 40)." — `P02/PADRAO.md:21`.
- **[TEXTO EM USO]** Passo a passo herdado do P01: listar o que é fixo "olhando de perto" com "quantidade, cor e desenho" e "detalhar o que costuma sair errado: frente do forno, maçanetas, pés de mesa"; decidir a arrumação; definir as duas versões (simples: "nenhum ou quase nenhum objeto novo. Cama branca com manta areia"; completa: "poucos objetos em aveia, areia, cinza-quente e cerâmica clara. Vaso vazio ou livro liso. **Nunca flor.**"); dizer a luz real; gerar da original; conferir ampliado, lado a lado — `P01/PADRAO.md:9-21`.
- **[TEXTO EM USO]** Lista de conferência antes de entregar (P01, vale no P02): mesmo cômodo, tamanho, janela e vista; mesma quantidade de móveis, cor e desenho iguais; "Forno, fogão, fechaduras, tomadas, puxadores e pés de móveis iguais à original"; verticais retas, recorte igual; "Luz da mesma direção, com cantos mais escuros; reflexos mantidos"; "Madeira sem laranja, veios diferentes entre si, nitidez natural"; "Defeito fixo do imóvel não foi escondido"; objetos novos só os combinados, com sombra e tamanho reais; sem texto, flor ou pessoa — `P01/PADRAO.md:23-32`. No P02 soma os critérios 7, 8, 12, 22, 25, 44 e 45 — `P02/PADRAO.md:18`.
- **[TEXTO EM USO]** "O mesmo texto não gera imagem idêntica duas vezes. O padrão fixa o processo e o estilo; a conferência garante o resultado." — `P01/PADRAO.md:43`.

**Tamanho dos pedidos (contagem feita nesta pesquisa com `wc`, sobre a saída do `gerar.py`)**

| Pedido | Palavras sem a linha do Codex | Campo `fixos` | Campo `arrumacao` | Campo `realismo` | Texto fixo |
|---|---|---|---|---|---|
| Cozinha simples | 726 | 203 | 95 | 200 | 216 (com a linha do Codex e os marcadores) |
| Quarto simples | 576 | 55 | 19 | 261 | idem |

**Pedido completo 1 · cozinha simples** — saída literal de `python3 -B padroes/02-interiores-realismo/gerar.py padroes/02-interiores-realismo/exemplos/cozinha-simples.json`, rodado em 25/12/2026. `P02/PADRAO.md:25` diz que este "é o texto exato da cozinha final". O primeiro parágrafo é a instrução ao Codex e não vai para o OpenArt.

```text
Use only the built-in image_gen tool (no API key, no CLI, no code-based editing), once, passing the attached image as input, and save the result unchanged in the current directory as foto.png. Pass the following request to the tool literally:

Edit the attached photo, a real room in a vacation rental apartment. It must look like the same photo, taken on the same day by an interior photographer, after someone tidied the room. The guest will compare the image with the actual place.

Keep identical: white two-door refrigerator; wood upper cabinet and base cabinet with aluminum handles; white range hood; black countertop with sink and faucet; black glass cooktop with controls to the right of the burners; black oven with a smooth front, a small window, and no rotary knobs, with the control strip above the oven door; mosaic tile band in white, beige, gray, and black, with the joints between the sheets; glossy white wall tiles in a large format, wide horizontal rectangles, with only the few faint joints visible in the photo and no additional joints; black-framed window with ribbed glass only in the left and center panels, while the right panel is plain, flat, and black, with no ribs; electrical outlets; wood-look floor next to the base cabinet, black strip, and marbled porcelain tile; tall wooden bar table with a mosaic wood top and two identical wide legs, one in front and the other at the back right, each with vertical slats; the front leg keeps its full width, both posts, and all its slats, in the same position as in the photo; the slats of the back leg remain visible under the tabletop, as in the photo; two round wooden stools; two geometric rugs. Do not renovate, do not swap materials, and do not change the size of the room.

Tidying: remove the objects on top of the refrigerator, the trash can, the oven towel, the dish rack, the sponge, the glass, the thermos, and the loose cords. Reposition the two stools: side by side in front of the bar table, on the side facing the kitchen, close to it and slightly tucked under the tabletop, both fully or almost fully visible, with even spacing between them. There are exactly two stools in the entire image, never three; the stool that was under the table is one of these two, so nothing remains underneath the table.

New objects, only these: none. The countertop and the table stay empty.

Light: the same as in the photo, from the ceiling lamp, but with neutral white and no bluish cast. Keep the soft lamp reflections on the glossy tiles, the dark nighttime window, and the natural light falloff toward the corners and under the cabinet. Do not turn it into daylight.

Light and materials, so that highlights, shadows, and shapes describe the same space. Source: a single ceiling lamp; all highlights and shadows come from it, and brightness falls off gradually with distance. Shadows: each leg of the stools, table, and refrigerator has a thin, dark contact shadow that widens and softens as it moves away; gaps between doors and drawers and the area under the cabinet receive less light, with no black outlines. Reflections by material: soft lamp reflections on the tiles; polished black countertop faintly mirroring the mosaic, more at grazing angles; discreet room reflections on the oven and cooktop glass; bright lines curving along the faucet; broad, diffuse sheen on the satin refrigerator; low, uneven sheen on wood; no sheen on the rugs. Form: round seats as ellipses consistent with the camera, slightly rounded edges catching light, visible thickness in doors, tabletop, and handles. Surface: wood grain and pores at the correct scale for the distance; signs of use only where the original photo already shows them, without creating wear, dirt, or dust. Wood and floor tint only the neighboring white slightly. Focus on the whole room, with distant corners slightly less sharp and very fine, even grain.

Camera: same viewpoint and same framing. Correct only the tilt, keeping the vertical lines of the architecture straight.

Realism: preserve the irregularities of the real photo, such as different grain in each piece of wood, non-repeating floor pattern, reflections on glossy surfaces, joints, light signs of use, and small creases. Restrained colors, no orange-looking wood. Soft contrast, with some lighter areas and some darker areas. Natural lens sharpness, with no hard outlines, no smooth plastic-looking surfaces, and no rendered or catalog look. No added text, no flowers, and no people. A single image, in the same aspect ratio and orientation as the attached photo.
```

**Pedido completo 2 · quarto simples** — saída literal de `python3 -B padroes/02-interiores-realismo/gerar.py padroes/02-interiores-realismo/exemplos/quarto-simples.json`, rodado em 25/12/2026. `P02/PADRAO.md:25-26` diz que este é o texto do quarto final "menos 'and the wardrobe' na linha da câmera (o prumo do guarda-roupa já está em *Form*)". Ou seja: o texto que de fato gerou o quarto final tinha a linha da câmera com "and the wardrobe"; o arquivo não guarda a frase inteira daquela versão.

```text
Use only the built-in image_gen tool (no API key, no CLI, no code-based editing), once, passing the attached image as input, and save the result unchanged in the current directory as foto.png. Pass the following request to the tool literally:

Edit the attached photo, a real room in a vacation rental apartment. It must look like the same photo, taken on the same day by an interior photographer, after someone tidied the room. The guest will compare the image with the actual place.

Keep identical: light grayish walls; wooden wardrobe with two doors, two vertical handles, and two drawers, with the lock and key on the upper drawer; double bed with a dark base and a headboard made of three slightly curved dark planks with gaps between them; two pillows; low dark dresser in the foreground; marbled porcelain tile floor. Do not renovate, do not swap materials, and do not change the size of the room.

Tidying: close the open drawer; remove the remote control, its holder, and the paper from the dresser; smooth the bedding.

New objects, only these: a white sheet with a folded-over top edge, white pillowcases on both pillows, and a grayish-sand cotton throw laid across the foot of the bed. The dresser stays empty.

Light: natural, coming from the same window or direction already seen in the photo, with the same falloff toward the corners and the same shadows. Correct the color cast and recover a little detail in the dark areas, without brightening everything evenly.

Light and materials, so that highlights, shadows, and shapes describe the same space. Source: window light from outside the frame, in the same direction as in the photo; follow that light from the wall to the bed and the floor, falling off gradually with distance. Shadows: the wardrobe feet, bed base, and dresser have a thin, dark contact shadow on the floor that widens and softens as it moves away; the headboard gaps, drawer gaps, and the space behind the wardrobe receive less light, with no black outlines. Reflections by material: broad, soft sheen on the dark headboard following the curve of the planks; low reflection on the dresser top, more visible at grazing angles; restrained reflection on the porcelain tile; nearly matte wardrobe; metal only as a small highlight on the lock; no sheen on fabric. Weight: the pillows give in the center and sink slightly into the mattress; the sheet is stretched with small creases at the corners; the throw falls with gravity, with thickness, uneven folds, and weave at the correct scale, with no fringe. Form: the wardrobe stands perfectly plumb, both of its sides exactly vertical and parallel to the image edges, with doors and drawers aligned; visible thickness in the planks and tops. Surface: wood grain and pores at the correct scale for the distance; signs of use only where the original photo already shows them, without creating wear, dirt, or dust. Wood tints only the neighboring white slightly. Focus on the whole room, with the distant part slightly less sharp and very fine, even grain.

Camera: same viewpoint and same framing. Correct only the tilt, keeping the vertical lines of the architecture straight.

Realism: preserve the irregularities of the real photo, such as different grain in each piece of wood, non-repeating floor pattern, reflections on glossy surfaces, joints, light signs of use, and small creases. Restrained colors, no orange-looking wood. Soft contrast, with some lighter areas and some darker areas. Natural lens sharpness, with no hard outlines, no smooth plastic-looking surfaces, and no rendered or catalog look. No added text, no flowers, and no people. A single image, in the same aspect ratio and orientation as the attached photo.
```

**Método de base (Verti v2, enviado pelo dono em 23/12/2026; `CLAUDE.md:41`)**
- **[TEXTO EM USO]** Ordem do pedido em sete passos: (1) definir a saída; (2) dizer qual imagem identifica o ambiente e qual serve só para um atributo; (3) "Liste os elementos observados que precisam permanecer idênticos. Especifique quantidade, posição e relação espacial. Separe o que pode ser arrumado."; (4) travar ponto de vista e proporção; (5) descrever fonte principal, superfície atingida, transição e lugar da sombra; (6) "Escreva os sinais de realismo e os motivos para recusar. Não empilhe marcas de câmera, nomes de lentes, filtros, grão e qualificadores genéricos."; (7) comparar com a base; "Em caso de alteração estrutural, recomece da origem. Se o defeito for localizado, use o arquivo anterior aprovado e altere somente aquela região." — `docs/metodo-verti/metodo-v2.md:124-132`.
- **[TEXTO EM USO]** "Uma instrução de preservação reduz a margem para invenção e não garante igualdade de pixels." e "considere a imagem devolvida uma candidata à revisão" — `metodo-v2.md:122`.
- **[TEXTO EM USO]** "Usar várias imagens de interiores como referência global pode transferir móveis, decoração e proporções indesejadas." — `metodo-v2.md:45`.
- **[TEXTO EM USO]** Sete "conflitos que explicam o risco de artificialidade" — `metodo-v2.md:23-31`: mudar o ponto de vista e preservar tudo ("Com uma única foto, a IA precisa inventar essas superfícies"); pedir sol baixo, sombras suaves e uma janela específica ao mesmo tempo; pedir madeira fiel e depois impor "nogueira" e "linho" ("Descreva o detalhe observável. Não especifique material sem confirmação."); pedir uma única fonte e perder o preenchimento; confundir HDR e artificialidade; forçar 3:2 com referências verticais; chamar de "foto real" uma base fictícia. O próprio texto avisa: "As causas estéticas abaixo são hipóteses a confirmar, não resultados de uma inspeção dessas saídas." — `metodo-v2.md:14`. → **[SUSPEITA NÃO TESTADA]** como causas.
- **[TEXTO EM USO]** Frases de preservação que aparecem nos pedidos prontos do kit: "Se uma região não tiver dados suficientes, mantenha a aparência original." (`pedidos/B-Quarto-20.txt:7`); "Se a modificação exigir reconstrução de uma parte oculta, mantenha essa parte como está." (`pedidos/E-Modelo-geral.txt:1`); "Não reconstrua partes ocultas nem remova danos. Se não houver informação suficiente para recuperar detalhe, não o invente. Preserve reflexos, sombras coerentes e textura natural, sem filtro geral, grão simulado ou desfoque artificial." (parágrafo final comum dos dez pedidos em `pedidos/Por-ambiente/*.txt:5`). Essas frases **não** estão no texto fixo do P01 nem do P02.
- **[TEXTO EM USO]** Pedido F, reparo local: "Parta da última versão aprovada. A original é a segunda imagem e serve para conferir [elemento]. Limite a intervenção à área [delimitação]. [...] Se o detalhe já existe no original, prefira recuperá-lo da própria origem." — `pedidos/F-Correcao-local.txt:1`. O método completa: "priorize uma camada do próprio arquivo alinhada e mascarada por um editor. Um segundo desenho da área pela IA pode repetir o erro." — `metodo-v2.md:172`. (Este caminho parte de uma imagem já gerada; a ordem do dono de 24/12 manda partir sempre da original. Ver seção 6.)
- **[TEXTO EM USO]** Verificação de fidelidade do Verti: sobreposição a 50% com a origem; a 100%, procurar "halo na janela, ruído plástico, linhas quebradas, trama repetida, letras redesenhadas ou reflexos impossíveis"; "Alteração material, falsa vista ou nova comodidade elimina a candidata para anúncio, mesmo que alguém a considere bonita. [...] Uma nota estética nunca compensa uma falha de fidelidade." — `metodo-v2.md:194-200`.
- **[TEXTO EM USO]** Escolha cega proposta: perguntar "Qual parece menos processada?", "Onde a luz entra?" e "O que você acha que existe ao lado da cama?"; "Se as duas opções forem equivalentes, escolha a que alterou menos o original." — `metodo-v2.md:202`. **[SUSPEITA NÃO TESTADA]**: "Escolha cega ainda não feita." — `rodada-5.md:20`.
- **[TEXTO EM USO]** Guia para o dono pedir imagens: "diga o papel de cada imagem, o que copiar dela e o que não copiar. Uma referência, uma ideia." — `docs/como-pedir.md:3`.

### Inferences
- O P02 herdou do Verti a ordem "inventário, câmera travada, luz existente, sinais de realismo", mas deixou de fora a cláusula de segurança "se não houver informação, mantenha a aparência original / não invente". O caso da marca do forno (ilegível na original, saiu com letras inventadas) é exatamente o tipo de região "sem dados". Se essa cláusula ajudaria, **ninguém testou**. [interpretação desta pesquisa]
- No pedido da cozinha, o inventário (203 palavras) e o campo de realismo (200 palavras) têm o mesmo peso em texto; no do quarto, o realismo (261) é quase cinco vezes o inventário (55). O arquivo não registra se essa proporção afeta a fidelidade. [interpretação desta pesquisa]
- O bloco fixo final repete, em forma genérica, coisas que o campo `realismo` já diz de modo específico (reflexos, veio, sinais de uso). O efeito dessa repetição não foi testado. [interpretação desta pesquisa]
- A linha da câmera pede ao gerador que corrija a inclinação. A correção **prévia** da foto por cálculo foi recusada pelo dono; a correção **dentro do pedido** continua no texto travado. São coisas diferentes, e as duas constam dos arquivos. [interpretação desta pesquisa]

### Gaps
- Faltam os textos `realismo` das versões completas e dos outros cômodos (`P02/PADRAO.md:31`). O P02 só tem dois exemplos; o P01 tem sete.
- Os pedidos exatos das versões intermediárias do teste de realismo (a "com bug" e as correções) não estão no repositório: "estudos e textos não foram salvos aqui" (`DECISOES.md:63`).

---

## 4. Todos os testes: o que mudou, o que saiu, que defeito apareceu

### Takeaway
Foram nove rodadas numeradas mais quatro testes avulsos em dois dias. O padrão que se repete: o gerador segura bem câmera, móveis grandes e paredes, e erra em detalhes pequenos e repetitivos (frente do forno, fechadura, pés de mesa, azulejo, vidro da janela, contagem de bancos, franja da manta, prumo do guarda-roupa). O que os arquivos registram como eficaz é descrever aquele item um por um e dizer a quantidade exata; mas cada correção de texto veio acompanhada de outro defeito em outro lugar, e quase tudo é uma amostra por condição.

### Cited Findings

**Linha do tempo dos testes**

| Rodada / teste | Base e gerador | O que foi mudado | O que saiu | Avaliação | Fonte |
|---|---|---|---|---|---|
| 1 (23/12) | foto fictícia; ChatGPT | "IA redesenha a foto; pedido só com regras de câmera" | — | dono: "pessimas. só a primeira estava decente" | `historico-rodadas-1-a-4.md:8` |
| 2 (23/12) | foto fictícia + uma referência do dono para luz e clima | pedido com o que preservar + ângulo e lente + direção de luz (texto literal em `historico:21-30`, com "full-frame camera", "prime lens", "subtle film grain", "Not CGI, not HDR") | sombra acertada, "laranja demais" (`estudo-fotografia.md:22`) | dono: "só após as referencias deram resultados satisfatórios"; depois, "aspecto não natural" | `historico:9` |
| 3 (23/12) | foto fictícia | pedido por sentimento, cor contida, sem referência | — | "não enviada nem avaliada" | `historico:10` |
| 4 (23/12) | código próprio; IA só em remendo | inclinação, cor, clareamento por área e corte por código | "a foto continuou chapada, acinzentada, sem textura e com o enquadramento ruim da original" | dono: "horrivel", "amadora"; descartado | `historico:11`, `historico:32-34` |
| 5 (23/12) | base fictícia arrumada uma vez; ChatGPT; 1536 x 1024; uma amostra por condição | texto G idêntico com e sem referência (A, B, C); pedidos dirigidos B e C; D = novo ângulo | ver tabela abaixo | B dirigida escolhida; C dirigida reprovada | `rodada-5.md:3-20` |
| 5, OpenArt (23/12) | mesma base, referência e pedido B | só o modelo | ver seção 2 | Nano Banana 3 e GPT Image 2.6 reprovadas por inventar manta e colcha | `rodada-5.md:22-34` |
| 6 (23/12) | versão escolhida da rodada 5; ChatGPT | acrescentar só decoração solta, quatro composições | câmera igual (0,6 a 1,1 px); fixos iguais "salvo variação leve de veio na madeira"; "travesseiros foram arrumados e ficaram mais cheios" | dono aprovou a 4 sem flor e a 1 como opção simples | `rodada-6-decoracao.md:17-29` |
| 6, ajustes 4a e 4b | **base: a própria composição 4 (imagem de IA)** | trocar só o que está no criado-mudo (vaso vazio; livro sem letras) | — | referências visuais do P01 (`P01/PADRAO.md:40-41`) | `rodada-6-decoracao.md:28-45` |
| 7 (24/12) | primeiras fotos reais; ChatGPT; uma amostra por cômodo | pedido com inventário fixo por cômodo, arrumação, decoração, câmera, luz "natural e difusa" | ver defeitos abaixo | dono: cozinha com "aspecto de falso" | `rodada-7-fotos-reais.md` |
| 8 (24/12) | mesmas fotos, sempre da original; ChatGPT | luz descrita como a que já existe; bloco "Realismo"; duas versões; bancos reposicionados | ver defeitos abaixo | aprovada: Padrão 01 | `rodada-8-realismo.md` |
| 9 (24/12) | Padrão 01 sem alteração; OpenArt GPT Image 2.6 | só o gerador | ver seção 2 | levou à troca de gerador | `rodada-9-padrao-01-no-openart.md` |
| Ajuste de luz no ChatGPT (24/12) | duas fotos, duas amostras novas de cada | parágrafo "Exposure and color" (testado em português) | brancos 2 a 7 pontos mais escuros; ver seção 2 | aguarda aprovação | `docs/geradores.md:12-32` |
| P01 em inglês (24/12) | ChatGPT, uma amostra de cozinha e uma de quarto | só o idioma | "mesmo estilo"; forno e manta com defeito | — | `01-interiores-natural-en/LEIA.md:8-9` |
| Realismo em inglês no OpenArt (24/12) | cozinha e quarto simples | campo de realismo + correções de inventário | ver defeitos abaixo | virou Padrão 02 | `docs/geradores.md:34-40`, `P02/PADRAO.md:23-31` |
| Endireitar a original (24/12) | mesmo texto do P02 e mesmo gerador; uma amostra por caso | só a foto de entrada, corrigida por cálculo | ver abaixo | **recusado pelo dono** | `docs/geradores.md:42-53` |

**Rodada 5, detalhe** — `rodada-5.md:7-18`

| Versão | Pedido | Desvio mediano | L* p10 / p50 / p90 | Conferência registrada |
|---|---|---|---|---|
| Base | | | 16 / 41 / 57 | |
| A | G, sem referência | 0,9 px | 21 / 51 / 70 | "fiel, segue amarelada" |
| B | G + ref. 20 | 1,0 px | 20 / 49 / 71 | "junta da cabeceira mais marcada, dobras reforçadas" |
| C | G + ref. 15 | 0,9 px | 22 / 53 / 70 | "fiel, próxima de A" |
| B dirigida | B + ref. 20 | 1,0 px | 23 / 48 / 70 | "**escolhida**: cabeceira, gaveta, nicho e muro iguais; lençol levemente lilás perto da janela" |
| C dirigida | C + ref. 15 | 0,8 px | 17 / 36 / 63 | "**reprovada**: madeira mais clara e veio novo, puxador com cara de metal, trama e dobras inventadas no lençol" |
| D | D + ref. 20 | outro ângulo | | "passagem ao lado da cama e lateral do criado foram supostas; tábuas da cabeceira mudaram" |

- **[RESULTADO DE TESTE]** "Desvio medido por pontos correspondentes entre base e versão. Ele mede posição, não prova que cor e textura são iguais." — `rodada-5.md:17`.
- **[RESULTADO DE TESTE]** "O texto G muda pouco com ou sem referência. A diferença grande veio dos pedidos dirigidos. Com uma amostra por condição, é só indício." — `rodada-5.md:18`.
- **[RESULTADO DE TESTE]** "O enquadramento torto continua, porque o método trava a câmera. Resolver exige nova captura." — `rodada-5.md:19`. (Na rodada 7, "Pedir só as verticais retas resolveu o enquadramento torto." — `rodada-7-fotos-reais.md:30`.)

**Catálogo de defeitos, com a mudança de texto tentada e o resultado**

| # | Defeito observado | Onde | Mudança tentada | Resultado registrado | Fonte |
|---|---|---|---|---|---|
| 1 | Três botões inventados na frente do forno; pastilhas escurecidas | cozinha, rodada 7, 1ª versão | 2ª passagem pela IA "usando a original como prova" | corrigido; mas a 2ª passagem entrou na lista de causas do "aspecto de falso" e foi proibida depois | `rodada-7:25`, `rodada-8:9`, `DECISOES.md:65` |
| 2 | Alavanca inventada na fechadura | jantar, rodada 7, 1ª versão | idem | "a maçaneta ficou parecida, não idêntica" | `rodada-7:26` |
| 3 | Janela noturna virou luz de dia | cozinha, rodada 7 | rodada 8: texto de luz `lampada` ("dark nighttime window [...] Do not turn it into daylight") | rodada 9: "luz de noite mantida" | `rodada-7:27`, `rodada-8:26`, `rodada-9:6` |
| 4 | Cortina dourada perdeu brilho; cabeceira menos curva; desgastes pequenos sumiram | sala, quarto, beliche, rodada 7 | rodada 8: bloco "Realismo" (irregularidades, reflexos, marcas de uso) | rodada 8: "sem invenção encontrada; fechadura e desgaste da porta preservados" | `rodada-7:24`, `rodada-8:33` |
| 5 | "O sol no braço do sofá e na parede sumiu" | sala, rodada 8 | nenhuma registrada | em aberto | `rodada-8:33` |
| 6 | Ripado do pé de trás da mesa apagado | cozinha simples, rodada 8, 1ª versão | "Refeita da original, com a mesa descrita em detalhe" (texto: "dois pés largos iguais [...] cada um com ripas verticais; as ripas do pé do fundo continuam visíveis sob o tampo, como na foto") | corrigido nessa versão; no teste do OpenArt o pé da mesa voltou a precisar de correção (item 10) | `rodada-8:31`, `P01/exemplos/cozinha-simples.json:2` |
| 7 | "sobrou um resto escuro da lixeira atrás dos bancos" | cozinha, rodada 9 (OpenArt) | nenhuma registrada | em aberto | `rodada-9:6` |
| 8 | Faixa de comando acima da porta do forno sumiu | cozinha, ChatGPT ajustado e P01 em inglês | P02: "with the control strip above the oven door" no inventário | o arquivo não diz, item a item, se a faixa ficou certa na final | `geradores.md:31`, `LEIA.md:8`, `P02/exemplos/cozinha-simples.json:2` |
| 9 | Marca do forno alterada; depois "letras inventadas" | cozinha, P01 em inglês e teste de realismo | nenhuma: "na foto original não dá para ler" | **dono mandou deixar** | `LEIA.md:9`, `geradores.md:38`, `P02/PADRAO.md:30` |
| 10 | Terceiro banquinho; pé da mesa errado | cozinha, teste de realismo no OpenArt | 1ª correção: "exactly two stools in the entire image, never three; the stool that was under the table is one of these two"; pé da frente "keeps its full width, both posts, and all its slats" | "tirou o terceiro banquinho e refez o pé da mesa, **mas criou emendas nos azulejos e canelou o painel liso da janela**" | `geradores.md:37` |
| 11 | Emendas novas nos azulejos; painel liso da janela saiu canelado | cozinha, depois da 1ª correção | 2ª correção: "large format, wide horizontal rectangles, with only the few faint joints visible in the photo and no additional joints"; "ribbed glass only in the left and center panels, while the right panel is plain, flat, and black, with no ribs" | "A segunda corrigiu isso." | `geradores.md:38`, `P02/exemplos/cozinha-simples.json:2` |
| 12 | Cor mais viva na cozinha final que na versão "com bug" | cozinha final do P02 | nenhuma ainda | "Medido: a final ficou com madeira mais saturada e piso mais amarelo que a com bug, que estava mais perto da original no piso." Dono: a com bug, "tirando esse defeito, parece um pouco melhor" | `P02/PADRAO.md:27-28`, `DECISOES.md:66` |
| 13 | "o reflexo da lâmpada ficou liso demais" | cozinha final do P02 | na correção "também saiu do texto 'interrupted at the joints'" | "Testar a volta desse trecho e uma cor mais contida." | `P02/PADRAO.md:28-29` |
| 14 | Guarda-roupa inclinado | quarto, ChatGPT ajustado | P02: "Form: the wardrobe stands perfectly plumb, both of its sides exactly vertical and parallel to the image edges"; na versão que gerou a final, também "and the wardrobe" na linha da câmera | "Quarto: uma correção; guarda-roupa **quase** no prumo" | `geradores.md:31`, `geradores.md:36`, `P02/PADRAO.md:25-26` |
| 15 | Manta com franja | quarto, ChatGPT ajustado e P01 em inglês | P02: "with no fringe" no campo Weight | "manta sem franja" | `geradores.md:32`, `LEIA.md:9`, `geradores.md:36` |
| 16 | Pés do guarda-roupa quadrados (na foto são cilíndricos) | quarto, teste com a foto endireitada | nenhuma no texto | "O usuário escolheu ficar com o pé reto." | `geradores.md:52` |
| 17 | Inventou manta e colcha; mudou travesseiro | rodada 5, Nano Banana 3 e GPT Image 2.6, pedido B | Padrão 01 (lista fechada "New objects, only these") | rodada 9: "Desta vez não inventou objeto" (mas mudaram também a foto e a referência) | `rodada-5:31-32`, `rodada-9:8-9` |
| 18 | Madeira mais clara e veio novo; puxador com cara de metal; trama e dobras inventadas no lençol | rodada 5, C dirigida (pedido de relevo sob luz lateral) | — | reprovada | `rodada-5:14` |
| 19 | Lençol levemente lilás perto da janela | rodada 5, B dirigida | — | aceito na escolhida | `rodada-5:13` |
| 20 | Madeira alaranjada; lençol branco estourado; luz uniforme; aspecto de render | testes anteriores à rodada 2 | pedido com "no blown whites", cor contida | rodada 2 "ficou laranja demais"; "Cor deve ser mais contida" | `docs/referencia-visual.md:20-21`, `:32`, `estudo-fotografia.md:22` |

- **[RESULTADO DE TESTE]** O que resolveu no teste do OpenArt, nas palavras do arquivo: "dizer a quantidade exata ('exactly two stools, never three') e descrever azulejo, janela e pé da mesa um por um." — `docs/geradores.md:39`.
- **[RESULTADO DE TESTE]** Efeito do campo de realismo: "Uma amostra por pedido, então são indícios. Ganho mais claro: a manta, com peso e dobras desiguais. Luz e reflexos mudaram pouco." — `P02/PADRAO.md:24`.
- **[RESULTADO DE TESTE]** Medição das referências do dono contra os testes reprovados (claridade 0 a 100) — `docs/estudo-fotografia.md:15-23`:

| | Referências | Testes reprovados | Rodada 2 |
|---|---|---|---|
| Claridade mediana | 16 a 68 | 77 a 83 | 24 a 45 |
| Área em sombra | 15 a 92% | 6 a 15% | 34 a 56% |
| Intensidade de cor | 9 a 17 | 14 a 19 | 23 a 25 |

  "O erro dos reprovados era **claridade sem sombra**." "A rodada 2 acertou a sombra, mas ficou **laranja demais**." "Amostra pequena, com recortes escolhidos à mão: serve de guia, não de lei."

**Teste de endireitar a foto original antes de gerar (recusado; não usar)** — `docs/geradores.md:42-53`, ferramenta em `ferramentas/endireitar.py`

| | Tombo mediano sem correção | Com correção | Parte da foto mantida |
|---|---|---|---|
| Cozinha | 2,30° | 0,19° | 81% |
| Quarto | 0,87° | 0,10° | 70% |

- **[RESULTADO DE TESTE]** "Ganho: geladeira, mesa e guarda-roupa retos. Perda: quadro mais fechado; no quarto somem o pé da cama e parte da cômoda." "O corte precisa começar logo acima do móvel mais alto; o maior corte possível decepava o guarda-roupa." — `geradores.md:50-51`.
- **[TEXTO EM USO]** A ferramenta "Corrige a inclinacao da camera. Nao corrige o esticamento da lente. Supoe lente de celular de 26 mm." — `ferramentas/endireitar.py:4`. Cabeçalho: "teste recusado pelo usuario em 24/12/2026: fora do metodo, nao usar sem ordem dele" — `endireitar.py:1`.
- **[RESULTADO DE TESTE]** "uma quarta foi gerada antes da ordem de não refazer." — `geradores.md:53`.

**Erro do assistente contra limite do gerador, como os arquivos registram**

| Registrado como erro ou escolha do assistente (processo ou texto) | Registrado como limite ou comportamento do gerador |
|---|---|
| Passar a imagem de IA outra vez pela IA (rodada 7, cozinha e jantar) — `DECISOES.md:65`, `rodada-8:9` | Detalhes pequenos inventados: botões, alavanca, faixa de comando, marca — `rodada-7:31` ("é onde o gerador inventa") |
| Pedir luz "natural e difusa" numa cena noturna, o que virou dia — `rodada-7:19`, `:27`; corrigido no texto da rodada 8 | "O mesmo texto não gera imagem idêntica duas vezes." — `P01/PADRAO.md:43` |
| Tirar "interrupted at the joints" do texto durante uma correção, o que coincidiu com reflexo liso demais — `P02/PADRAO.md:28` | Marca ilegível na original sai com letras inventadas — `geradores.md:38` |
| Inventário pouco detalhado da mesa (ripado apagado) — `rodada-8:31` | Corrigir um item pode estragar outro (azulejo e janela depois da correção dos bancos) — `geradores.md:37` |
| Rodada 2: mudou "iluminação, ponto de vista, arrumação e acabamento juntos" — `metodo-v2.md:19` | "A IA que recebe a foto e devolve outra **redesenha todos os pontos** [...] Pedir 'não mude nada' reduz, mas não impede." — `estudo-fotografia.md:51-52` |
| Rodada 4: tentar criar luz por cálculo ("clarear por cálculo não cria luz") — `historico:33-34` | Com uma única foto, novo ângulo obriga a IA a supor o que não se vê — `rodada-5:15`, `metodo-v2.md:25` |
| Gerar uma quarta imagem no teste de endireitar — `geradores.md:53` | Falhas diferentes em amostras diferentes com o mesmo texto — `geradores.md:31-32` |

- **[INTERPRETAÇÃO DO ASSISTENTE]** Por que a cozinha da rodada 7 parecia falsa: "Luz igual em toda parte, reflexos do azulejo apagados, janela de noite virando dia, madeira alaranjada, nitidez demais e duas passagens pela IA." O título do trecho diz: "diagnóstico visual, não medido" — `rodada-8-realismo.md:8-9`. O dono disse não saber apontar a causa (`DECISOES.md:53-54`). Portanto as seis causas são hipótese do assistente; o que se sabe é que a versão refeita com o texto novo foi aprovada.

### Inferences
- As seis causas da "cara de falso" foram trocadas todas de uma vez entre a rodada 7 e a 8 (texto de luz, bloco de realismo, uma só passagem, bancos reposicionados, duas versões). Não dá para dizer qual delas resolveu. [interpretação desta pesquisa]
- Em pelo menos dois casos a correção por texto consertou o alvo e criou defeito em outro lugar (item 10 e itens 12 e 13). Com uma amostra por pedido, não se separa "efeito do texto novo" de "variação entre gerações". Os arquivos reconhecem isso ("são indícios"). [interpretação desta pesquisa]
- A observação do dono de que a versão "com bug" parecia um pouco melhor, junto com a medição de cor (final mais saturada e piso mais amarelo), é o único registro de que **acrescentar texto de correção pode ter piorado a naturalidade**. É um caso só. [interpretação desta pesquisa]

### Gaps
- Nenhum teste repetiu o mesmo pedido várias vezes para medir a variação natural do gerador. O Verti recomenda "duas ou três amostras independentes por condição" (`metodo-v2.md:186`); isso não foi feito.
- Os métodos de medição (desvio em pixels, L, saturação da madeira) não têm script no repositório; só os números.
- As imagens dos testes com fotos reais não estão no repositório (são de terceiros); só as fictícias das rodadas 2 a 6 em `docs/testes/`. Esta pesquisa não abriu imagem nenhuma.
- A rodada 3 nunca foi avaliada. A rodada 9 e o ajuste de luz do ChatGPT constam como "aguardando avaliação" nos próprios arquivos, embora a decisão de gerador tenha vindo depois.

---

## 5. Os 45 critérios de realismo fornecidos pelo dono

### Takeaway
O arquivo `P02/estudo-realismo.md` ("45 critérios, texto do usuário", `P02/PADRAO.md:7`) é uma lista de conferência visual em nove grupos, da fonte de luz ao acabamento de câmera, precedida de quatro leituras de fotos de produto. Ele ensina a **olhar e conferir**, não a escrever pedidos; o projeto é que o converteu em texto de pedido. O PDF de origem não está no repositório.

### Cited Findings

- **[TEXTO EM USO]** Abertura: "Quatro referências de produto e 45 critérios para analisar imagens. [...] As referências orientam a leitura visual e não comprovam como as imagens foram produzidas." — `P02/estudo-realismo.md:3`.
- **[TEXTO EM USO]** O PDF não entra no repositório "porque o repositório é público e ele traz imagens de terceiros" — `DECISOES.md:66`.

**Leitura das quatro referências** (`estudo-realismo.md:5-53`)

| Ref. | O que ensina | "O que conferir" (literal) |
|---|---|---|
| 28 · Peão preto | reflexo do ambiente; reflexo em superfície curva; brilho e acabamento; contato com a superfície | "Se o mesmo brilho atravessa esfera, anel e haste sem mudar de forma, revise o reflexo." (`:17`) |
| 27 · Frasco âmbar | dois acabamentos; espessura e absorção; refração e reflexos internos; cáustica | "Nem todo vidro projeta uma mancha intensa. Se ela aparece, deve ter relação com a fonte e o frasco." (`:29`) |
| 26 · Extintores | materiais vizinhos; rugosidade variável; pintura brilhante; etiqueta e curvatura ("confira letras, símbolos e números contra o arquivo aprovado", `:37`) | "Falta uma superfície de apoio visível. [...] Para uma cena apoiada, faça uma tomada com sombra real." (`:41`) |
| 25 · Hidrante | poeira e relevo; desgaste de borda; gravidade e encaixe; junções e escurecimento ("Investigue três causas possíveis antes de editar a área", `:49`) | "O desgaste deve corresponder ao estado real do produto. Na venda de uma peça nova, preserve o acabamento novo." (`:53`) |

**Os 45 critérios, agrupados como no arquivo** (texto resumido; os literais estão nas linhas indicadas)

*Da fonte ao reflexo* — "Compare a origem da luz, a região escura e o brilho na superfície. Esses três sinais precisam descrever o mesmo espaço." (`:57`)

| Grupo | Nº | Critério | O que diz |
|---|---|---|---|
| Iluminação (`:59-69`) | 1 | Direção | De onde vem a luz principal; conferir posição de brilhos e sombras |
| | 2 | Tamanho aparente da fonte | Fonte ampla suaviza a transição da sombra |
| | 3 | Intensidade e queda da luz | Diferença entre perto e longe da fonte precisa fazer sentido no espaço |
| | 4 | Luz indireta e preenchimento | Chão, paredes e rebatedores devolvem luz ao lado escuro |
| | 5 | Cor das fontes | Onde entra luz fria ou quente e onde se misturam |
| Sombras e contato (`:71-81`) | 6 | Sombra própria | Face voltada para longe da luz perde claridade conforme o formato |
| | 7 | Sombra projetada | Como o bloqueio da fonte desenha a sombra no chão, parede ou outra peça |
| | 8 | Sombra de contato | Faixa de união entre objeto e apoio |
| | 9 | Penumbra | Onde a borda da sombra é mais suave e como varia com a distância |
| | 10 | Oclusão ambiente | Fendas e encaixes recebem menos luz indireta. "Evite contornar tudo de preto." |
| Reflexos e brilho (`:83-93`) | 11 | Reflexo especular | Posição e largura do brilho revelam orientação da superfície e forma da fonte |
| | 12 | Reflexo do entorno | O que o objeto espelha, mesmo fora do enquadramento |
| | 13 | Curvatura do reflexo | A mesma área clara se deforma de modo diferente em esfera e cilindro |
| | 14 | Rugosidade | Superfícies ásperas espalham o reflexo |
| | 15 | Efeito Fresnel | Em vidro, água e verniz, o reflexo fica mais evidente de raspão |

*Da forma à superfície* — "A forma explica como o objeto foi construído. A aparência da superfície dá pistas sobre o acabamento e o uso." (`:97`)

| Grupo | Nº | Critério | O que diz |
|---|---|---|---|
| Transparência e cor (`:99-109`) | 16 | Transmissão | Quanta luz atravessa a peça |
| | 17 | Refração | Bordas vistas através do material se deslocam ou curvam |
| | 18 | Absorção e espessura | Trajeto maior em material colorido filtra mais luz |
| | 19 | Reflexões internas | Retorno da luz entre as faces de peça transparente |
| | 20 | Cáusticas | Luz concentrada em desenhos claros sobre outra superfície |
| Forma e construção (`:111-121`) | 21 | Silhueta e proporções | O contorno descreve o objeto visto pequeno? Tamanho de tampas, alças e bases |
| | 22 | Perspectiva e elipses | Círculos em ângulo viram elipses; comparar aros e eixos |
| | 23 | Chanfros e arredondamentos | Pequenas transições na quina capturam luz; largura combina com o acabamento |
| | 24 | Espessura e encaixes | Tampas, soldas, parafusos, costuras e junções têm espessura e posição próprias |
| | 25 | Peso e equilíbrio | Onde cada peça se sustenta; tensão de fios, alças, tecidos e correntes |
| Superfície e uso (`:123-133`) | 26 | Cor local | Cor do acabamento longe de reflexos intensos e sombras profundas |
| | 27 | Microtextura | Poros, fibras e grão "na escala correta para a distância da câmera" |
| | 28 | Variação de acabamento | Zonas foscas, polidas, úmidas ou oleosas na mesma peça |
| | 29 | Desgaste por atrito | "Faz sentido que a tinta esteja gasta ali?" Quinas, puxadores, apoios |
| | 30 | Poeira e oxidação | Exposição, água, gravidade e uso; diferenciar sujeira, corrosão e sombra |

*Outros sinais de realismo* — "Alguns efeitos só aparecem em materiais ou condições específicos. Escolha o que faz sentido para a cena." (`:137`)

| Grupo | Nº | Critério | O que diz |
|---|---|---|---|
| Outros materiais (`:139-149`) | 31 | Anisotropia | Em aço escovado e cetim, a direção das fibras altera a forma do brilho |
| | 32 | Translucidez e espalhamento interno | Uva, folha, pele difundem luz por dentro, sobretudo nas bordas finas |
| | 33 | Menisco e tensão superficial | Encontro de líquido e recipiente curva a superfície |
| | 34 | Umidade e condensação | Gotas aderem, se unem e escorrem; tamanhos variados |
| | 35 | Deformação sob carga | "Almofadas cedem, tecidos dobram e recheios se comprimem. Localize a força que causa a mudança." |
| Ambiente e movimento (`:151-161`) | 36 | Luz colorida rebatida | Objeto colorido tinge a superfície vizinha; "mais local que um filtro" |
| | 37 | Escala e sobreposição | Pratos, talheres, portas e móveis ajudam a estimar tamanho e distância |
| | 38 | Perspectiva atmosférica | Névoa reduz contraste e saturação à distância; "Verifique a vista da janela." |
| | 39 | Vapor e partículas | Contraluz revela vapor real; transparência irregular |
| | 40 | Movimento e tempo de exposição | Arrasto acompanha a direção do movimento |
| Câmera e acabamento (`:163-173`) | 41 | Plano de foco e profundidade | "A nitidez muda com a distância." |
| | 42 | Exposição e transições tonais | "Proteja detalhes na louça e no tecido. Um pequeno reflexo pode ser mais claro do que o restante." |
| | 43 | Balanço de branco | "Confira um neutro conhecido sob a luz principal. Respeite diferenças locais de temperatura." |
| | 44 | Ruído, nitidez e redução de ruído | "A 100%, procure manchas lisas, contornos claros, texturas repetidas ou granulação excessiva." |
| | 45 | Coerência de detalhes | "Cheque textos, logotipos, contagens, reflexos e peças finas. Compare com o original antes de aprovar." |

**Aplicação declarada no próprio estudo** (`estudo-realismo.md:175-181`)
- Produto novo: "Preserve o acabamento de fábrica. [...] A ausência de desgaste pode ser exatamente o que torna a foto fiel."
- Gastronomia: umidade onde o alimento é úmido, textura seca na crosta; "Compare com a porção servida antes de aprovar."
- Hospedagem: "Siga a luz desde a abertura até a cama e o piso. Confira se a sombra toca o pé do móvel e se o espelho mostra o que existe do outro lado. Preserve a vista e a escala."

**Fontes que o estudo cita** (`estudo-realismo.md:183-191`; não foram abertas nesta pesquisa): Broncolor (qualidade da luz e bordas de sombra); Adobe Substance 3D (rugosidade e reflexão especular; depósitos em áreas côncavas); livro *Physically Based Rendering* (reflexão, refração, Fresnel); Chaos (cáusticas); Blender (anisotropia, transmissão, dispersão sob a superfície); USGS (menisco); Cambridge in Colour (profundidade de campo).

**Como o projeto usa os 45** (`P02/PADRAO.md:7-21`)
- Entram no campo `realismo`: 1 a 15, 21 a 31, 35, 36, 41, 44.
- Entram só na conferência final: 7, 8, 12, 22, 25, 44 e 45.
- Ficam de fora em cômodo sem isso: 16 a 20, 33, 34, 38 a 40.
- **Sem destino declarado no `PADRAO.md`**: 32 (translucidez), 37 (escala e sobreposição), 42 (exposição e transições tonais) e 43 (balanço de branco). [contagem desta pesquisa]

### Inferences
- O critério 45 ("Cheque textos, logotipos, contagens [...] Compare com o original antes de aprovar") descreve exatamente os defeitos mais frequentes dos testes: marca do forno, terceiro banquinho, ripas. Ele está na conferência, mas não vira frase no pedido além das contagens. [interpretação desta pesquisa]
- Os critérios 42 e 43 (exposição e balanço de branco) tratam justamente da queixa do dono sobre luz "vibrante" e "estourada" e não têm lugar declarado no campo `realismo`; a cor é tratada só no texto de luz e na frase "Restrained colors, no orange-looking wood". [interpretação desta pesquisa]
- As fontes do estudo são, em boa parte, de computação gráfica e renderização 3D. O estudo usa vocabulário de render (oclusão ambiente, Fresnel, anisotropia) para conferir fotos; o bloco fixo do pedido, ao mesmo tempo, pede "no rendered or catalog look". Se termos de render num pedido puxam o resultado para aparência de render, **ninguém testou**. [suspeita desta pesquisa, não testada]

### Gaps
- O PDF original e as quatro imagens de referência não estão no repositório; não dá para conferir se o texto salvo corresponde página a página.
- Não há teste que compare o mesmo cômodo com e sem o campo `realismo` em várias amostras. O único registro é "Luz e reflexos mudaram pouco" com uma amostra (`P02/PADRAO.md:24`).

---

## 6. Lições registradas e regras de plataforma que limitam a edição

### Takeaway
As lições do projeto dizem que a naturalidade vem de manter a luz e as irregularidades que a foto já tem, de um inventário detalhado e de uma só passagem pela IA. Os dois estudos de cor acrescentam um critério de publicação: a foto pode ser corrigida, mas o que aparece tem de ser o que se entrega; Airbnb e iFood têm cláusulas escritas sobre edição com IA, e a decoração inserida por edição é o ponto mais sensível.

### Cited Findings

**Lições dos testes**
- **[INTERPRETAÇÃO DO ASSISTENTE]** "Inventário detalhado do que é fixo, por cômodo, segura bem a fidelidade." "Ampliar e comparar eletrodomésticos, fechaduras e tomadas: é onde o gerador inventa." — `rodada-7-fotos-reais.md:30-31`.
- **[INTERPRETAÇÃO DO ASSISTENTE]** "Conserto grande se refaz da foto original. Evitar passar a imagem da IA de novo pela IA." — `rodada-8-realismo.md:35-36`. (Depois virou ordem do dono, mais forte: nunca.)
- **[TEXTO EM USO]** O que foi reprovado e por quê, no padrão: "Tratamento por código: 'parece uma foto amadora'." "Cozinha da rodada 7: 'aspecto de falso'. Luz igual em tudo, reflexos apagados, janela de noite virando dia, madeira laranja, duas passagens na IA." — `P01/PADRAO.md:34-36`.
- **[INTERPRETAÇÃO DO ASSISTENTE]** "Problema em aberto: Refazer a imagem dá luz e ângulo de fotógrafo, mas redesenha detalhes e pode parecer IA. Só tratar preserva tudo, mas não salva foto ruim." — `historico-rodadas-1-a-4.md:36-37`.
- **[INTERPRETAÇÃO DO ASSISTENTE]** Rodada 1: "Termos como 'full frame' e 'prime' não definem posição da janela, direção das sombras ou reflexo." Decisão: "Substituir os rótulos por relações visíveis." — `metodo-v2.md:18`. O texto diz que isso é hipótese (`metodo-v2.md:14`).
- **[TEXTO EM USO]** Referência visual aprovada pelo dono (23/12/2026): "Uma fonte de luz lateral e baixa; sombra desenhada [...] Nunca luz chapada."; "Branco nunca puro."; reprovado antes: "Luz uniforme, lençol branco estourado, madeira alaranjada, aspecto de render, enquadramento sem protagonista." — `docs/referencia-visual.md:7-8`, `:20-21`. Correção: a rodada 2, "refeita inteira por IA", "vale como direção de luz, **não como método de entrega**" — `referencia-visual.md:32`.
- **[TEXTO EM USO]** "Atenção no Airbnb: não simular sol que o quarto não recebe." — `referencia-visual.md:29`.
- **[TEXTO EM USO]** Estudo de fotografia (substituído pelo Verti, fica como consulta): "Luz dura e estranha ao ambiente é 'o jeito mais rápido' de parecer barato"; "Clarear tudo mata o clima"; cor contida, "branco nunca estourado" — `docs/estudo-fotografia.md:36-42`. São opiniões de profissionais citadas ali; o próprio arquivo marca o grau de leitura das fontes (`:64-73`).

**Naturalidade na imagem (estudo de cores v2; "ainda não virou regra do método", `PROXIMA_SESSAO.md:4`)**
- **[TEXTO DO ESTUDO, fato citado]** Num teste com 14 métodos de mapeamento de tons, sobre **qualidade geral percebida**, contraste (0,37) e cor (0,36) tiveram os maiores coeficientes, seguidos de ausência de defeitos como halos (0,21), brilho (0,07) e detalhe (0,06); "Os coeficientes não são parcelas percentuais." — Cores v2 `:174`.
- **[TEXTO DO ESTUDO, fato lido em resumos]** "Em dois estudos pequenos, a naturalidade caiu quando o matiz se afastou do original, e houve preferência por imagens um pouco mais coloridas, até um ponto a partir do qual a avaliação piora" — Cores v2 `:176`.
- **[TEXTO DO ESTUDO, inferência dele]** "Foto 'chapada' = perda de contraste geral, causada por levantar todas as sombras e baixar todos os claros. Foto 'falsa' = cor deslocada em coisas que todos conhecem (pele, madeira, grama, céu, parede branca), vivacidade além do ponto e halos em volta de janelas." — Cores v2 `:180`.
- **[TEXTO DO ESTUDO]** "Corrigir dominante não é trocar a cor do material. [...] corrigir a tinta que a luz deixou, sem mudar a identidade da madeira, da pintura ou do alimento." — Cores v2 `:182`.
- **[TEXTO DO ESTUDO] R3, balanço de branco com referência confiável:** cartão cinza sob a mesma luz; em luz mista, conferir zonas em separado; sem cartão, só superfície que se **sabe** neutra, com textura e sem estouro ("Toalha creme, parede 'branca' de tom desconhecido e reflexo brilhante de louça não servem"); na dúvida, preservar a aparência da foto original; "Quando falha: quando não há referência nem ninguém que conheça a cena; aí a correção vira gosto." Exceção: "quando a luz quente das lâmpadas é o que o ambiente oferece à noite, apagá-la por completo remove uma característica real." — Cores v2 `:393-401`.
- **[TEXTO DO ESTUDO] R4, controle de naturalidade:** recuperar janela e cantos com moderação; inspecionar halos; conferir estouros; "subir a vivacidade aos poucos e voltar um passo quando madeira, pele ou planta começarem a parecer pintadas"; "piso de madeira que fica alaranjado vivo depois da edição indica excesso." — Cores v2 `:403`.
- **[TEXTO DO ESTUDO] R1:** conferir "lado a lado com a original, numa imagem só; nenhuma parede mudou de cor; nenhum elemento fixo sumiu ou surgiu; proporções do cômodo preservadas"; exceção: "banheiro sem janela, iluminado só por lâmpada quente; clarear e neutralizar por completo cria um ambiente que não existe." — Cores v2 `:389`.
- **[TEXTO DO ESTUDO] Conferência do arquivo antes de exportar** (original a 100%; histograma por canal; conta-gotas em neutro conhecido; reabrir a exportação em tamanho real e em miniatura) — Cores v2 `:456-463`.

**Parecer de revisão (achados A09 e A10)**
- **[TEXTO DO PARECER] A09:** luz do ambiente e aparência da fotografia precisam de critérios próprios. Texto de substituição: "Na captação, registre a direção e a distribuição da luz e verifique a cor de objetos conhecidos. Na edição, examine exposição, dominantes de cor, textura e transições. [...] Preserve proporções e não use a edição para prometer mais espaço." — Revisão `:212-227`.
- **[TEXTO DO PARECER] A10:** "Proibir qualquer mudança de matiz entra em conflito com corrigir uma dominante de iluminação." A documentação do Camera Raw "recomenda um neutro conhecido ou uma área branca com detalhe". "A neutralização total não é uma solução universal. Preferência do público por uma versão mais fria tampouco comprova fidelidade." Trecho pronto: "Corrija dominantes sem mudar a identidade da madeira, da pintura ou do alimento. Se todos os canais perderam detalhe na captura, refaça a foto ou use outra exposição real disponível." Validação: "Examinar lado a lado o arquivo inicial, a referência e a exportação. Conferir em ampliação real halos, textura e bordas." — Revisão `:229-240`.

**Regras de plataforma e lei (achado A02 e seção 7 do parecer; seção 4.9 do estudo)**
- **[TEXTO DO PARECER] Airbnb, cláusula sobre edição digital:** as fotos e a descrição "devem representar com precisão o espaço fornecido"; o Airbnb pedirá a remoção do conteúdo "se IA ou outra tecnologia digital tiver sido usada para editar falhas, ocultar danos, adicionar comodidades ou atributos que não façam parte de uma acomodação ou, de outra forma, deturpar o anúncio". "Em violações repetidas ou graves, o anúncio ou o anfitrião pode ser suspenso ou removido, e o anfitrião pode perder o status de Superhost." Fonte citada: regras do Airbnb para anfitriões, precisão do anúncio, `https://www.airbnb.com.br/help/article/2895` — Revisão `:92`. (O estudo v2 marca essa fonte como "não conferidas por mim": Cores v2 `:474`. O estudo de fotografia já citava a mesma regra: `estudo-fotografia.md:59`.)
- **[PROPOSTA AGUARDANDO] Regra de edição para imóveis, tirada da cláusula:** "não apagar nem disfarçar por edição defeito ou dano do imóvel; não acrescentar por edição móvel, objeto, equipamento ou vista que não esteja lá; não alterar por edição nada que faça o imóvel parecer diferente do que é. Corrigir luz, cor, perspectiva e corte é permitido enquanto a foto continuar igual ao lugar." "depende de aprovação da empresa (seção 5, decisão 7)" — Revisão `:94-102`, `:539`.
- **[PROPOSTA AGUARDANDO] Decoração:** "Objeto de decoração pode entrar na foto publicada se fizer parte da montagem que o hóspede vai encontrar, validada com o anfitrião. Se a decoração for apenas um projeto, entregue-a como simulação separada, fora do anúncio." — Revisão `:100`. Decisão 2 do parecer: "Objeto inserido por edição não entra na foto publicada [...] Objeto físico colocado para a foto entra se fizer parte da montagem que o hóspede vai encontrar." — Revisão `:531`. No estudo v2: se os objetos ainda não estão no imóvel, "a imagem é **proposta de decoração**, entregue em separado, não foto de anúncio. Essa é a proposta da empresa que aguarda decisão do dono." — Cores v2 `:471`, `:747`.
- **[TEXTO DO PARECER] iFood, comunicado de 29/01/2026:** exige "representação fiel e indicação clara do caráter ilustrativo para imagens geradas ou aprimoradas por IA"; trata também de retoques e modificações; medidas: "moderação do conteúdo, advertência, suspensão do estabelecimento e, na reincidência, desativação da conta". Fonte citada: `https://institucional.ifood.com.br/clientes/foto-com-ia-ifood/` — Revisão `:63`. Frases de aviso dadas como exemplo: "Imagem meramente ilustrativa" e "Foto gerada por inteligência artificial, apenas para fins ilustrativos" — Revisão `:71`. "O aviso não corrige uma oferta enganosa." — Revisão `:75`.
- **[TEXTO DO PARECER] iFood, ajuste simples:** o guia de parceiros ensina brilho, contraste, saturação ("no máximo 10% para mais ou para menos"), leve nitidez e corte, sem pedir aviso; "A correção de balanço de branco não está na lista do guia." — Revisão `:77`.
- **[PROPOSTA AGUARDANDO] Regra de quatro itens para o iFood:** ajuste da foto inteira que só a deixa igual ao prato real segue sem aviso; retoque que apaga, acrescenta ou troca algo leva o aviso; foto com ingrediente, quantidade ou acompanhamento que não vai na entrega não se publica; foto de banco de imagens é ilustrativa — Revisão `:79-82`; "é proposta, e não regra do iFood" — Revisão `:86`; decisão 6 — Revisão `:535`.
- **[TEXTO DO ESTUDO] Alcance sobre o serviço:** "o método em uso parte da foto original e a trata com IA. Uma imagem de cardápio feita assim é, pela leitura direta do comunicado, 'aprimorada por IA'." O aviso "não vai dentro da imagem" (regra de imagem sem texto); vai no cadastro do item — Cores v2 `:479-480`. O próprio estudo lista essa leitura entre as conclusões que podem estar erradas — Cores v2 `:765`.
- **[TEXTO DO PARECER] Código de Defesa do Consumidor:** arts. 30, 31 e 37 (oferta, informação correta, publicidade enganosa); art. 36, parágrafo único (manter os dados que sustentam a mensagem publicitária); art. 38 (ônus da prova da veracidade em quem patrocina); arts. 66, 67 e 69 (crimes: afirmação falsa ou enganosa, publicidade que se sabe ou deveria saber enganosa, deixar de organizar os dados). "Se e como esses artigos alcançam quem edita a foto é pergunta para advogado (seção 5, decisão 9)." — Revisão `:104`, `:541`.
- **[TEXTO DO PARECER] O que guardar de cada trabalho:** "o arquivo original, o arquivo entregue, uma foto de referência do prato ou do cômodo como ele é, a lista do que foi alterado por edição e a aprovação escrita do cliente." — Revisão `:356`. Item novo de conferência, "Fidelidade digital": pôr original e exportação lado a lado e listar "o que foi apagado, acrescentado ou trocado por edição"; desfazer se houver defeito apagado, algo acrescentado que não existe, ou ingrediente, quantidade ou acompanhamento alterado — Revisão `:353`.
- **[TEXTO DO PARECER] Seção 7 (registro das correções de 25/12/2026):** entraram a cláusula do Airbnb, as punições, a regra de edição, o item "Fidelidade digital", os arts. 36, 38, 66, 67 e 69 e a lista do que guardar — Revisão `:675-677`. Dependem de decisão da empresa: a regra de quatro itens do iFood e a regra de edição para imóveis — Revisão `:690-696`. Não conferido: "Esta versão corrigida não passou por leitura independente"; "Dezoito dos 89 endereços citados não abriram na revisão", entre eles "a página da lei no site da Câmara (a lei foi lida no site do Planalto)" — Revisão `:698-706`.

### Inferences
- Há uma tensão aberta entre duas coisas que os arquivos registram: a regra aprovada "decoração solta pode entrar" (`CLAUDE.md:23`) e a leitura do parecer de que objeto inserido por edição não deve ir para a foto publicada no Airbnb, a não ser que exista no imóvel (Revisão `:531`). A conciliação proposta (o anfitrião ter os objetos, ou a imagem ser "proposta de decoração") está sem ok do dono desde 23/12/2026 (`CLAUDE.md:50`). [interpretação desta pesquisa]
- "Tidying" por edição (tirar lixeira, pano, fios) é arrumação de coisa solta, que o método trata como equivalente a arrumar o cômodo antes de clicar. A cláusula do Airbnb citada fala de falhas, danos, comodidades e atributos; a lista de conferência do P01 já tem "Defeito fixo do imóvel não foi escondido". Nenhum arquivo trata do caso em que o objeto retirado encobria um defeito, salvo o Verti: "Se a roupa encobre um defeito ou uma característica que o hóspede deve conhecer, a solução é uma nova foto." (`metodo-v2.md:110`). [interpretação desta pesquisa]
- O pedido do P02 manda neutralizar o branco ("neutral white and no bluish cast") sem referência neutra da cena. Pelo critério R3/A10, sem referência "a correção vira gosto". O método não tem etapa de cartão cinza nem de validação com quem conhece o cômodo. [interpretação desta pesquisa]

### Gaps
- Os estudos de cor "não alteram o método sem ordem" do dono (`DECISOES.md:69`, `:71`). Nada da seção 4.9 nem do parecer é regra em vigor.
- As páginas do Airbnb e do iFood não foram abertas nesta pesquisa; os textos acima são como o parecer e o estudo os citam. O estudo v2 declara não ter conferido a página do Airbnb.
- Regras de foto do iFood já apareciam como "Falta estudar" em `estudo-fotografia.md:62`; a área autenticada do Portal do Parceiro "não foi examinada por ninguém" (Cores v2 `:482`).

---

## 7. O que continua desconhecido ou nunca foi testado

### Takeaway
Quase tudo o que o método afirma sobre causas vem de uma amostra por condição e de diagnóstico visual. Os próprios arquivos listam três testes a fazer (voltar "interrupted at the joints", cor mais contida, parágrafo de luz em inglês). O tamanho do pedido, o efeito isolado do campo de realismo e a variação entre gerações idênticas nunca foram medidos.

### Cited Findings

**Pendências que os arquivos registram**
- **[SUSPEITA NÃO TESTADA]** "Testar a volta desse trecho ['interrupted at the joints'] e uma cor mais contida." — `P02/PADRAO.md:28-29`.
- **[SUSPEITA NÃO TESTADA]** Versão em inglês do parágrafo "Exposure and color" para o ChatGPT — `docs/geradores.md:18`.
- **[SUSPEITA NÃO TESTADA]** Os outros cinco exemplos do P01 em inglês nunca foram gerados; o P01 em inglês não foi testado no OpenArt — `01-interiores-natural-en/LEIA.md:9`.
- **[PENDÊNCIA]** "Faltam os textos `realismo` das versões completas e dos outros cômodos." — `P02/PADRAO.md:31`. "completas de sala, quarto e jantar pela receita nova" — `PROXIMA_SESSAO.md:6`.
- **[SUSPEITA NÃO TESTADA]** Escolha cega entre candidatas: "ainda não feita" — `rodada-5.md:20`.
- **[SUSPEITA NÃO TESTADA]** Sombra localizada como sinal de luxo: "[Hipótese]. Nenhuma fonte testou o caso." — Cores v2 `:391`; "O protocolo abaixo é proposta do parecer; nenhum ensaio foi feito." — Cores v2 `:415`.
- **[PENDÊNCIA]** Local privado para as fotos reais aprovadas: "a definir pelo usuário" — `P01/PADRAO.md:42`, `PROXIMA_SESSAO.md:6`.
- **[PROPOSTA AGUARDANDO]** As duas propostas do `CLAUDE.md` (melhorar sem inventar; decoração publicada) e as nove decisões do parecer — `CLAUDE.md:46-50`, Revisão `:528-541`, Cores v2 `:743-753`.
- **[PENDÊNCIA DO DONO]** Distorção de lente de celular: o dono observou que as fotos de celular "acabam saindo um pouco distorcidas" (`DECISOES.md:66`) e depois recusou a correção por cálculo. A ferramenta testada só corrigia inclinação, não o esticamento da lente (`endireitar.py:4`). O efeito do esticamento da lente sobre a "cara de IA" nunca foi testado.

**O que nenhum arquivo testou (levantado nesta pesquisa)**
- **[SUSPEITA NÃO TESTADA] Pedido mais curto funciona melhor?** Não há nenhum registro sobre comprimento do pedido: nem teste, nem suspeita escrita. A busca por "curto", "shorter" e "tamanho do pedido" nos arquivos do método não achou nada. O que existe são dados soltos: os pedidos atuais têm 726 e 576 palavras; os pedidos do kit Verti têm um parágrafo a quatro; a rodada 5 notou que o texto controlado G "muda pouco" e que "a diferença grande veio dos pedidos dirigidos" (`rodada-5.md:18`); e a cozinha final, com mais texto de correção, saiu mais saturada que a "com bug" (`P02/PADRAO.md:27`). Nenhum desses dados isola o comprimento.
- **[SUSPEITA NÃO TESTADA]** Efeito isolado do campo `realismo` (mesma foto, com e sem o campo, várias amostras).
- **[SUSPEITA NÃO TESTADA]** Variação entre gerações com texto e foto idênticos (quantas saem com defeito de inventário em dez, por exemplo).
- **[SUSPEITA NÃO TESTADA]** Efeito do idioma (português contra inglês) com o mesmo conteúdo e várias amostras.
- **[SUSPEITA NÃO TESTADA]** Parâmetros do gerador: qualidade alta contra média, 2k contra outro tamanho, `autoEnhancePrompt` ligado. Só a combinação em uso foi rodada.
- **[SUSPEITA NÃO TESTADA]** Cláusula "se não houver informação, mantenha a aparência original / não invente" (do Verti) aplicada ao caso da marca do forno.
- **[SUSPEITA NÃO TESTADA]** Edição local (máscara ou camada do original por cima da imagem gerada) para devolver detalhes exatos como marca, fechadura e pés. O Verti recomenda "uma camada do próprio arquivo alinhada e mascarada por um editor" (`metodo-v2.md:172`); o projeto nunca experimentou isso depois da rodada 4, e a rodada 4 testou outra coisa (tratar a foto inteira por código).
- **[SUSPEITA NÃO TESTADA]** Se palavras de render no pedido (oclusão, Fresnel, "grain") puxam o resultado para aparência de render; se listar negativos ("no plastic-looking surfaces, no rendered or catalog look") ajuda ou atrapalha.
- **[SUSPEITA NÃO TESTADA]** Avaliação por pessoas de fora: até hoje o único juiz de "parece IA" foi o dono, e a conferência de fidelidade foi feita pelo assistente.

### Inferences
- O conhecimento mais firme do projeto é de processo (partir da original, uma passagem, inventário detalhado, conferir ampliado), porque foi confirmado por reprovações e aprovações claras do dono. O conhecimento sobre **quais palavras** do pedido produzem naturalidade é fraco: mudou junto com muitas outras coisas e foi visto em uma amostra. [interpretação desta pesquisa]
- A regra "uma imagem por pedido, sem refazer" impede, na prática do dia a dia, os testes com várias amostras que resolveriam essas dúvidas. Um teste desses precisaria de ordem expressa do dono, fora do fluxo de entrega. [interpretação desta pesquisa]

### Gaps
- Não há histórico do git nesta cópia (a pasta não é um repositório git aqui), então não foi possível ver versões anteriores dos textos de pedido nem a "versão 1" do estudo de fotografia citada em `estudo-fotografia.md:6`.
- `coordenacao/diario.md` e `coordenacao/estado-nuvem.md` não trazem nada sobre imagens (quatro e duas linhas).
- Não foram lidos nesta pesquisa: `docs/instagram.md`, `Cores luz e emoções.md` (versão 1.0), `Revisao Cores luz e emoções v1.md` (versão não corrigida), as notas de `research_notes/Cores luz e emoções/` e o resto das duas versões finais fora das seções pedidas.

---

## Índice dos arquivos lidos

| Arquivo | O que tem |
|---|---|
| `CLAUDE.md` | regras do projeto, com data e citação curta do dono |
| `DECISOES.md` | decisões do dono, na ordem, com as palavras dele |
| `COLABORACAO.md` | divisão entre as duas sessões; nada sobre método de imagem |
| `docs/PROXIMA_SESSAO.md` | estado atual e pendências |
| `padroes/README.md` | regras de guarda dos padrões |
| `padroes/01-interiores-natural/` | Padrão 01 (português): `PADRAO.md`, `pedido-fixo.txt`, `luz.json`, `gerar.py`, 7 exemplos, `TRAVA.sha256` |
| `padroes/01-interiores-natural-en/` | o mesmo em inglês; `LEIA.md` com o teste da tradução |
| `padroes/02-interiores-realismo/` | Padrão 02 (em uso): `PADRAO.md`, `estudo-realismo.md` (45 critérios), `pedido-fixo.txt`, `luz.json`, `gerar.py`, 2 exemplos |
| `docs/geradores.md` | gerador em uso, parâmetros, medidas de luz, teste de realismo, teste de endireitar |
| `docs/como-pedir.md` | modelo para o dono pedir e avaliar imagens |
| `docs/estudo-fotografia.md` | estudo de fotografia v2 (substituído pelo Verti; consulta) |
| `docs/referencia-visual.md` | descrição das 13 referências aprovadas e do que foi reprovado |
| `docs/metodo-verti/metodo-v2.md` | método de base enviado pelo dono (rotas, captação, tratamento, estrutura do pedido, validação, atlas) |
| `docs/metodo-verti/pedidos/` | pedidos A a G e dez pedidos por ambiente |
| `docs/metodo-verti/historico-rodadas-1-a-4.md`, `rodada-5.md`, `rodada-6-decoracao.md`, `rodada-7-fotos-reais.md`, `rodada-8-realismo.md`, `rodada-9-padrao-01-no-openart.md` | registro de cada rodada |
| `docs/testes/` | 20 imagens JPG das rodadas fictícias (só os nomes foram lidos) |
| `ferramentas/endireitar.py` | ferramenta do teste recusado |
| `docs/estudos/reports/Cores luz e emoções v2.md` | seções 3.6, 4.6 (R1 a R10), 4.8, 4.9 e "Decisões que continuam com o dono" |
| `docs/estudos/reports/Revisao Cores luz e emoções v1 corrigida.md` | achados A02, A09, A10, tabela das dez decisões, conferência, decisões da empresa e seção 7 |
