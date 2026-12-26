# Uma foto só permite reenquadrar; o resto pede câmera

Versão 1.0, de 26/12/2026.

**O que é este arquivo.** Estudo sobre posição da câmera, enquadramento e as sensações que eles passam, em fotos de imóveis de aluguel (Airbnb) e de pratos (iFood). Ele se liga ao estudo de cor e luz da empresa (*Cores luz e emoções v2.md*, versão 2.0, de 25/12/2026). Segue o roteiro "Pesquisador Profissional", nas seis seções pedidas.

**Códigos.** **E01, E02…** remetem à tabela de evidências da seção 5.5. **CL-E01, CL-E02…** são os códigos do estudo de cor e luz (versão 2.0); **CL-R2** e **CL-R10** são recomendações daquele estudo. **T1 a T9** são os testes propostos na seção 4.6.

**Etiquetas.** **[Fato]** = resultado documentado em fonte lida, geometria ou especificação. **[Inferência]** = conclusão tirada de fatos, ainda não testada. **[Hipótese]** = suposição plausível sem dado. **[Convenção]** = prática de ofício ou orientação de plataforma, sem teste controlado encontrado. **[Preferência]** = gosto declarado de um autor ou escolha estética. **[Mito]** = afirmação popular sem origem que se possa conferir. **[Não comprovado]** = afirmação testada que não se confirmou, ou que vai além do que foi medido.

**Quatro tipos de resultado, sempre separados.** *Associação* = o que aparece junto em dados observados (não prova causa). *Preferência* = o que as pessoas dizem achar mais bonito. *Impressão declarada* = nota que a pessoa dá ao ver a imagem (luxo, confiança, tamanho). *Comportamento* = escolha, clique, pedido ou reserva. Um resultado de um tipo não vale como prova de outro.

**Nenhum número deste estudo é previsão de resultado comercial.** Cada número vale para o país, a amostra, a versão e a unidade indicados.

---

## 1. Resposta principal

**O limite central, dito sem rodeio.** [Fato] A perspectiva de uma foto depende só do lugar onde a câmera estava (E01). A partir de **uma** foto, só o reenquadramento conserva todos os objetos: cortar, nivelar e, com limite, endireitar as linhas. Essas operações reorganizam pontos da imagem que já existem (E01, E02, E03). Uma posição de câmera nova (mais baixa, mais alta, mais para o lado, mais para trás, outro canto) exige duas coisas que a foto não tem: a distância de cada ponto e o conteúdo do que estava escondido atrás dos móveis (E04). Quem entrega isso refaz a imagem e inventa essas partes. Os brilhos e reflexos também precisam ser inventados, porque mudam de lugar quando a câmera se move; as sombras escondidas, idem (E06).

**Resposta honesta ao pedido "perspectivas diferentes sem alterar os objetos originais".** É possível em parte.
- **Possível, com fidelidade total:** enquadramentos diferentes da mesma foto. De uma foto aberta saem um plano geral, um plano médio e um detalhe. O corte equivale a ter usado uma lente mais fechada no mesmo lugar (E01). A leitura muda bastante e nada é criado.
- **Não é possível sem alterar os objetos:** outro ponto de vista. Os testes publicados mostram editores de imagem por IA errando a posição de câmera pedida e mexendo em fundo e objetos (E05), e errando sombras, reflexos e brilhos (E06). Para o gerador em uso na empresa não achei nenhuma avaliação publicada desse tipo; o fabricante admite falhas de consistência e de composição (E09). [Inferência] Um ponto de vista realmente novo só é fiel se vier de **outra foto real**.
- A confiança nesta parte é **alta** para a geometria (princípio físico) e **média** para o desempenho da IA (poucos testes, modelos de 2025 e início de 2026, um deles feito por quem vende o modelo vencedor).

**Imóveis: o que valoriza, e com que base.**
- **Câmera nivelada, linhas verticais retas.** [Convenção] É a regra mais consensual do ofício e da plataforma (E20, E24). [Fato, apoio indireto] Há preferência estética medida por linhas horizontais e verticais e por formas paralelas à moldura, mas em pinturas abstratas e capas de disco, não em cômodos (E50). Nenhum experimento encontrado mede desconforto com foto torta (E51).
- **Altura entre o quadril e o peito** (cerca de 0,9 a 1,5 m, ajustada aos móveis). [Convenção] Sem teste (E21, E22). [Fato, com alcance reduzido] Em realidade virtual, um ponto de vista muito baixo fez salas parecerem maiores (E43). Não foi medido em foto de celular.
- **Vista frontal ou de canto.** [Preferência] Fotógrafos de design dizem que a frontal é mais "elegante"; o mercado imobiliário diz que a de canto mostra melhor a planta. As duas afirmações se contradizem quanto a tamanho e nenhuma tem teste (E25, E26).
- **Campo de visão.** [Convenção] O ofício fica entre 16 e 24 mm para vista geral; a câmera principal do celular (cerca de 26 mm) já está no lado fechado; a ultra-angular (13 mm) está fora do que o Airbnb aceita de fotógrafo contratado (E27, E11). [Fato] Foto de lente muito aberta parece mais funda do que o cômodo é, porque as pessoas a olham de longe demais (E42).
- **O que a foto mostra pesa mais do que a técnica.** [Fato, associação] Num estudo de duas cidades dos EUA, o conteúdo da capa (sala, decoração) se associou mais às reservas do que os atributos estéticos (E56).

**Sensações: onde há medida e onde só há costume.**

| Impressão | O que sustenta | Tipo | Confiança |
|---|---|---|---|
| Confiança | Câmera na altura dos olhos, sem inclinar, teve nota de confiança maior que a de baixo (E39). Foi medido com **rostos em vídeo**, não com cômodos. A plataforma pede câmera neutra "para uma visão realista" (E20) | Impressão declarada; convenção | Baixa para cômodos |
| Amplitude | Ponto de vista baixo em realidade virtual (E43); luz nas paredes em sala real (CL-E26); teto e paredes claros (E66, CL-E20); janela maior na imagem (E67). Lente aberta "aumenta" o cômodo, com risco de decepção (E42, E44) | Impressão declarada | Média a baixa; nada medido em foto de anúncio |
| Calma, ordem | Simetria esquerda-direita associada a mais dias reservados numa versão preliminar (E53, E54); linhas retas preferidas (E50). "Horizontal acalma" é linguagem de manual | Associação; preferência | Baixa |
| Aconchego, intimidade | Plano fechado de detalhe "para transmitir intimidade" é orientação do Airbnb Luxe (E32). Luz quente e baixa ligada a aconchego e relaxamento em salas reais (CL-E26, CL-E27) | Convenção; impressão declarada (luz) | Baixa para a câmera |
| Luxo | Um conjunto de experimentos com **produtos** ligou câmera de baixo a luxo percebido (E36). Testes mais próximos do nosso caso deram nulo: joias (E37) e quartos de hotel (E38). O roteiro do Airbnb Luxe não usa câmera mais baixa nem lente mais fechada (E31) | Impressão declarada; nulos | **Baixa. "Câmera baixa = luxo" é [Não comprovado] para cômodos** |
| Minimalismo | Menos cores diferentes na imagem ligado a mais status (E57); espaço em volta do produto ligado a prestígio (E49, E60). Evidência contrária: o simples é lido como mais barato de fazer (E58); para oferta popular, proximidade funciona melhor que distância (E59) | Impressão declarada; associação | Baixa para cômodos; nenhuma fonte mediu cômodo |

**Comida.** [Convenção] As plataformas e o ofício concordam: 45° como padrão, porque imita quem está sentado à mesa; de cima para prato plano (pizza, bowl, açaí); de lado para o que vale pela altura (hambúrguer, bolo, bebida) (E74, E75). [Fato, comportamento] Um artigo revisado por pares mostrou que a foto de cima levou a **menos** escolha de comida não saudável do que a vista do comensal, por parecer menos vívida (E70). Uma monografia de graduação foi na mesma direção para sabor percebido e vontade de comer (E71). [Inferência] Para cardápio de entrega, isso pede cautela com a vista de cima como padrão único. A confiança é baixa a média: um artigo lido só em resumo e um trabalho de graduação.

**Ligação com a luz.** Nenhum estudo encontrado varia ao mesmo tempo posição da câmera e direção da luz (E63). [Inferência] Os dois são escolhidos juntos na captura: a posição da câmera em relação à janela decide se a luz é frontal (chapada), lateral (relevo e sombra) ou contraluz (janela estourada, brilho em líquidos) (E29, E78). Depois da foto feita, a direção da luz está fixada. A tabela combinada está na seção 4.2.

**A direção aprovada, "luxo e minimalismo por ângulo, luz e sombra".** Ela é decisão do dono e este estudo não a altera. O relato honesto:
- **Ângulo:** a evidência de que o ângulo da câmera, sozinho, produza luxo é fina e, nos casos mais parecidos com o nosso, nula (E36 a E38). Não achei nenhuma meta-análise (E41).
- **Minimalismo:** tem apoio parcial e uma evidência contrária séria (E57, E58). Nada foi medido em fotos de cômodos.
- **Sombra:** o estudo de cor e luz já registrou que a dispersão do brilho se associou a menos dias reservados numa versão preliminar (CL-E33) e que "luxo" nunca foi resultado medido de iluminação. Este estudo não muda esse quadro.
- **O que a evidência apoia melhor** é mais modesto: foto nivelada, legível, com aparência profissional (E68), centrada (E46), com menos cores soltas (E57) e fiel ao lugar. Isso é compatível com a direção, mas não a prova. Os testes T1, T4, T5 e T9 medem o que falta.

**Brasil.** Não encontrei estudo brasileiro experimental ou de plataforma sobre ponto de vista em foto de hospedagem ou comida (E62). Toda a evidência vem dos EUA, da Europa, da China e da Malásia.

---

## 2. Objetivo e escopo

**Pergunta central.** Quais posições de câmera e enquadramentos valorizam fotos de imóveis de aluguel e de pratos, que impressão cada um passa, como isso se liga à luz, e quanto disso dá para obter quando a empresa parte de uma única foto amadora de celular?

**Perguntas menores e o que mudaria a conclusão.**

| Pergunta | Evidência adequada | O que mudaria a resposta |
|---|---|---|
| A altura, o ângulo e a lente mudam a impressão do cômodo? | Experimento com fotos do mesmo cômodo em posições diferentes | Um experimento com fotos de interiores em tela de celular. Não achei nenhum |
| Frontal ou de canto? | Idem | Idem |
| Há base medida para "luxo" e "minimalismo" por câmera? | Experimentos com impressão declarada e comportamento | Estudo com cômodos fotografados. Não achei |
| Que ângulo serve a cada prato? | Experimento cruzando ângulo e tipo de prato; pedidos reais | Qualquer um dos dois. Não achei |
| O que se obtém de uma foto só? | Geometria; testes de editores por IA | Avaliação independente do gerador em uso mostrando objetos preservados em mudança de vista |
| Como câmera e luz se combinam? | Estudo que varie as duas | Não achei nenhum |

**Para quem.** O dono de uma pequena empresa brasileira de melhoramento de marca, que não é especialista em fotografia, óptica ou psicologia.

**Critérios de sucesso.** O leitor consegue: saber, para cada escolha de câmera, se a base é fato, convenção ou gosto; saber que luz ela pede; saber se sai da foto existente ou se pede foto nova; pedir fotos melhores a um anfitrião ou restaurante; e reconhecer onde a evidência acaba.

**Regras fixas da empresa respeitadas neste estudo.** A foto fica fiel ao lugar real, sem mudar característica fixa. O resultado tem de parecer fotografia profissional de verdade. Toda geração parte da foto original. Os objetos originais são preservados. Só entra decoração solta, sem flor. Nenhuma imagem de cliente leva texto. A correção de distorção de lente e de perspectiva foi testada e recusada pelo dono em 24/12/2026 e está fora do método; o que este estudo diz sobre ela vem marcado **"fora do método atual"**. A direção "luxo e minimalismo por ângulo, luz e sombra" é decisão do dono. Onde a evidência entra em tensão com uma regra, o texto diz; nenhuma regra é declarada alterada.

**O que fica fora.** Vídeo, drone, fotos externas, plantas baixas, tratamento de cor (está no estudo de cor e luz) e a redação de pedidos ao gerador de imagens (é assunto do outro estudo encomendado em 25/12/2026). Este texto não é parecer jurídico.

**Vocabulário mínimo.**
- **Ponto de vista** (*vantage point*) = o lugar e a altura onde a câmera está.
- **Perspectiva** = a relação de tamanho e de sobreposição entre o que está perto e o que está longe. Depende só do ponto de vista.
- **Paralaxe** (*parallax*) = quando a câmera se move, o que está perto se desloca mais que o que está longe, e aparecem partes antes escondidas.
- **Campo de visão** (*field of view*) = quanto da cena cabe na foto. **Distância focal** (*focal length*), em milímetros = o número da lente; menor número, campo mais aberto. **Grande-angular** (*wide-angle*) = lente de campo aberto.
- **Corte** (*crop*) = aproveitar só uma parte da foto.
- **Nivelar** = girar a foto para o horizonte ficar reto.
- **Verticais convergentes** (*converging verticals*, *keystone*) = paredes e portas que parecem se inclinar uma para a outra. Aparecem quando a câmera é inclinada para cima ou para baixo.
- **Endireitar** (correção de perspectiva; a transformação se chama **homografia**, *homography*) = deformar a imagem para as verticais voltarem a ficar paralelas.
- **Um ponto de fuga** (*one-point perspective*, vista frontal, *straight-on*) = câmera de frente para uma parede. **Dois pontos de fuga** (*two-point perspective*, vista de canto, *corner shot*) = câmera apontada para a quina.
- **Vinheta** (*vignette*, em interiores) = pequena cena de detalhe (mesa lateral, luminária). Não é o escurecimento das bordas.
- **Espaço negativo** (*negative space*) = área vazia em volta do assunto.
- **Brilho especular** (*specular highlight*) = o reflexo direto da luz em superfície lisa (molho, vidro, piso polido).
- **Contraluz** (*backlight*) = luz que vem de trás do assunto, na direção da câmera.
- **Síntese de nova vista** (*novel view synthesis*) = programa que gera a imagem de outro ponto de vista. **Estender o quadro** (*outpainting*) = gerar o que estaria além das bordas.

---

## 3. Estudo

### 3.1 O que uma única foto contém, e o que ela não contém

**[Fato]** Duas fotos da mesma cena, feitas do mesmo lugar, têm a mesma perspectiva, qualquer que seja a lente. Se uma foto aberta for cortada para mostrar o mesmo trecho de uma foto de lente fechada, o conteúdo é o mesmo (E01). Por isso o corte é a única "troca de lente" possível depois da foto feita.

**[Fato]** Endireitar as verticais é uma deformação da imagem existente. Ela equivale a girar a câmera sem tirá-la do lugar e imita o que uma lente profissional de deslocamento (*shift lens*) registraria daquele ponto (E02, E03). Não cria conteúdo. Custa três coisas: perde-se área nas bordas, as partes esticadas perdem definição, e os objetos mudam de proporção se a inclinação for grande (E03). **Fora do método atual:** a ferramenta da empresa que fazia isso por cálculo foi recusada em 24/12/2026. O pedido em uso no Padrão 02 manda o gerador manter "o mesmo ponto de vista e o mesmo enquadramento" e corrigir só a inclinação, deixando as verticais retas (conferido por mim no arquivo do pedido). Ou seja: hoje a correção da inclinação é feita pelo gerador, não por cálculo.

**[Fato]** A mesma transformação não serve para simular a câmera andando. Quando a câmera se desloca, a conta certa depende da distância de cada superfície: a que serve para a parede do fundo está errada para a cama que está mais perto (E02). Aplicar uma só à foto inteira deforma tudo o que está fora do plano escolhido.

**[Fato]** Os programas que geram outra vista preservam o que era visível e **preenchem de forma plausível** o que estava encoberto. Essa é a própria definição de acerto usada num conjunto de teste de 2025 (E04). O que estava atrás da cama, a lateral de um armário, o chão sob a mesa: nada disso foi fotografado.

**[Fato]** Num teste de 2026 com editores de uso geral, o erro de ponto de vista ficou entre 0,80 e 0,92 em quatro editores conhecidos; o modelo dos próprios autores do teste teve 0,243 (E05). O erro de deslocamento é a distância entre a câmera obtida e a pedida, dividida pela distância entre a pedida e a original. [Inferência] Por essa fórmula, um editor que não movesse a câmera teria erro 1,0 nessa parte; os quatro ficaram perto disso. Ressalvas: o teste foi criado por quem vende o modelo vencedor, não tem réplica, não inclui o gerador em uso na empresa, e as notas não registram como os erros de deslocamento e de giro se somam no número final.

**[Fato]** Os autores de um modelo de câmera virtual declaram que ele vai pior com **uma só imagem de entrada** em cenas de imóveis, por ambiguidade de escala, e quando a vista pedida se afasta muito da original (E07). Um teste de realismo físico de outubro de 2025 conclui que a edição por IA "ainda está longe" de acertar sombras, reflexos e brilhos (E06). A documentação do fabricante do gerador em uso admite dificuldade de manter consistência e de posicionar elementos com precisão, e não fala de controle de câmera (E09). Um complemento vendido para "múltiplos ângulos" foi treinado com cenas sintéticas e não tem teste independente (E08).

**[Fato, óptica básica; registrado nas notas sem fonte aberta]** A sombra projetada sobre superfície fosca pertence à cena e não muda quando a câmera se move; o que muda é quanto dela se vê. O brilho especular e os reflexos em espelho, vidro e piso polido mudam de lugar com a câmera. **[Inferência]** Uma vista nova precisa de reflexos que a foto não contém e de trechos de sombra que estavam escondidos. Cozinha, banheiro, piso laminado e prato com molho são onde o erro tende a aparecer primeiro.

**[Fato]** Estender o quadro cria piso, parede e teto que ninguém fotografou, e portanto tamanho aparente (E13, E17). Abrir o campo além do original é invenção, tanto quanto mover a câmera.

**[Fato, cálculo meu a partir das notas, refeito]** Custo do corte em resolução, para uma lente ideal: cortar de 26 mm para o campo de 35 mm deixa 55% dos pontos da imagem; de 26 para 50 mm, 27%; de 13 para 24 mm, 29% (E12). Um detalhe tirado de uma foto aberta pode não ter resolução para uso grande.

### 3.2 Altura e ângulo vertical: a crença "de baixo é poderoso" é fraca para cômodos

**[Fato, impressão declarada, lido em resumo]** O estudo clássico (EUA, 1992, dois experimentos) mediu a **avaliação do produto** (*product evaluations*). O efeito do ângulo apareceu quando a motivação para processar o anúncio (*processing motivation*) era baixa ou moderada, não quando era alta. Com motivação baixa, olhar o produto de baixo para cima deu a melhor avaliação; com motivação moderada, a altura dos olhos (*eye-level*) deu a melhor (E33). Um segundo artigo dos mesmos autores diz que propriedades de estilo (*stylistic properties*) só comunicam conceitos quando o observador processa bastante o anúncio (E34). **Os dois parecem dizer coisas diferentes sobre atenção; sem os textos completos não dá para conciliar.** Um terceiro estudo mostra que o mesmo ângulo ajuda um perfil de consumidor e prejudica outro (E35).

**[Fato, impressão declarada, lido em resumo]** Na Holanda, três experimentos com **pistas de verticalidade** (*verticality cues*: ângulo da câmera e orientação do fundo do anúncio) elevaram a **percepção de luxo do produto** (*perceptions of product luxury*). O efeito sobre a expectativa de preço e a consideração de compra variou com o produto e foi mais forte em pessoas de alta dominância social (E36). É o único estudo encontrado que liga ângulo de câmera a luxo. Trata de produtos, vem de um só laboratório, e não vi amostras nem tamanhos de efeito.

**[Não comprovado para o nosso caso]** Os testes mais próximos deram nulo:
- Joias, 98 estudantes mulheres na Holanda, três ângulos: nenhum efeito na intenção de compra nem na resposta afetiva (E37). É trabalho de graduação, com inclinação de 18° (o clássico usou 40°).
- **Quartos de hotel**, 455 viajantes num aeroporto da Malásia, seis fotos (ângulo alto, altura dos olhos e baixo, com e sem pessoa): nenhuma diferença significativa em relaxamento, conforto, segurança e acolhimento (E38). Os autores concluem que, quando a qualidade geral da foto é alta, essas pistas sozinhas têm impacto limitado. Li só o resumo; não sei quantos quartos diferentes foram usados. Mediu impressão declarada, não reserva.

**[Fato, impressão declarada]** O único estudo que mediu **confiança** (*trustworthiness*) usou 34 estudantes na Alemanha e 12 atores filmados. A nota foi maior na altura dos olhos (5,03) do que no ângulo baixo (4,27; diferença significativa) e no alto (4,57; diferença não significativa) (E39). São pessoas em vídeo, não cômodos; a amostra só detecta efeitos grandes.

**[Fato]** A base teórica "mais alto = mais poder" foi revista pelos próprios autores: uma réplica registrada com antecedência confirmou que o efeito da **magnitude** da elevação era falso positivo; só a **ordem** (quem está acima de quem) se sustenta (E40). **[Fato]** Não achei meta-análise nem revisão sistemática do efeito do ângulo vertical da câmera (E41). A ausência depende do alcance da busca.

**[Fato, com alcance reduzido]** Sobre tamanho: em realidade virtual, 31 observadores estimaram largura, profundidade e altura de salas. Todas as dimensões foram percebidas como maiores quando a **altura visual dos olhos** (*visual eye-height*) correspondia a estar sentado no chão, em comparação com estar de pé. Um segundo experimento, com 144 observadores, achou resultados comparáveis em salas reais e virtuais (E43). **[Inferência]** Câmera mais baixa provavelmente faz o cômodo parecer maior. Mas a altura testada é extrema e o meio não é foto em tela de celular. **[Não comprovado]** A crença de mercado oposta, de que o ângulo alto amplia o quarto, não tem teste que a sustente nas fontes lidas.

**[Convenção]** O ofício converge em câmera nivelada entre 1,2 e 1,5 m (E21). Os números divergem até dentro do roteiro do Airbnb para fotógrafos, que escreve "4ft or 1.5m": 4 pés são 1,22 m, não 1,5 m (conta conferida). A regra por cômodo é ficar 40 a 60 cm acima da bancada ou da cama (E22, fonte única). **[Preferência]** Dois fotógrafos de arquitetura declaram usar câmera mais baixa, perto de 0,8 a 0,9 m (E23). **[Fato]** O roteiro do Airbnb para imóveis de luxo usa a mesma altura do roteiro comum (E31). **[Convenção]** Falhas descritas: alto demais vira vista de cima e encolhe o cômodo; baixo demais corta pés de móveis e mostra a parte de baixo de bancadas (E21).

**[Inferência]** A foto amadora de celular costuma ser feita na altura dos olhos e inclinada para baixo. Fica acima da faixa do ofício e com as verticais abrindo. **Da foto existente:** a altura não se obtém por corte nem por endireitamento. Baixar a câmera muda o que fica escondido atrás de cada móvel. O que se corrige é só a inclinação.

### 3.3 Lente, campo de visão e o risco de o cômodo parecer maior do que é

**[Fato, lido em resumo]** Um estudo de percepção (EUA, 2012) explica por que a foto de lente curta parece expandida em profundidade: as pessoas têm uma **distância de visualização preferida** (*preferred viewing distance*) e, com ela, olham as fotos de lente curta de longe demais. A distorção de percepção ocorre porque não levam em conta essa distância errada (E42). **[Inferência]** Em celular, a foto de lente muito aberta tende a parecer mais funda do que o cômodo. Ninguém mediu isso em anúncio de aluguel.

**[Fato]** Não achei experimento revisado por pares que compare lentes em foto de imóvel e meça tamanho estimado, confiança ou intenção de reserva, nem dado sobre se o hóspede percebe a grande-angular (E44). O que existe é pesquisa de portal imobiliário britânico sem método publicado, relatos de compradores e regras de divulgação. **[Fato, orientação oficial britânica; não vale no Brasil]** As fotos devem "idealmente" ser feitas com lente normal; lente aberta em cômodo pequeno pede aviso; se a representação ficar injusta, não usar (E19). Dá um critério: o campo aberto é aceito, a aparência de tamanho falso não.

**[Convenção]** Faixas do Airbnb para fotógrafos: 16 a 20 mm para mostrar a planta, 20 a 24 mm para composição mais limpa, 35 a 50 mm para detalhes; nada mais aberto que 16 mm (E27). **[Preferência]** Fotógrafos de arquitetura dizem não passar de 24 mm e fazer menos imagens (E28). **[Fato]** O roteiro do Airbnb para imóveis de luxo usa as mesmas lentes do roteiro comum (E31).

**[Fato, especificação de um modelo]** Num celular recente, a câmera principal equivale a 26 mm e a ultra-angular a 13 mm, com campo de 120° (E11). Outros aparelhos variam. **[Fato, cálculo]** Para lente ideal, o campo horizontal é de 108° a 13 mm, 97° a 16 mm, 74° a 24 mm, 69° a 26 mm, 54° a 35 mm e 40° a 50 mm. O esticamento na borda lateral é de 1,70 vezes a 13 mm e 1,22 a 26 mm (E12, contas refeitas por mim). O celular corrige parte disso por programa; não foi medido.

**[Fato]** Numa lente muito aberta, os objetos parecem cada vez mais esticados perto da borda; a correção troca um defeito por outro (curva retas ou comprime a borda) e corta área (E10). **[Inferência]** A saída sem custo de fidelidade é cortar a faixa da borda onde o esticado aparece. **Fora do método atual:** qualquer correção de lente por programa.

### 3.4 Composição: o centro tem mais apoio que a regra dos terços

**[Não comprovado]** A regra dos terços (*rule of thirds*) não se sustentou nos testes diretos. Num estudo alemão, 20 avaliadores deram nota estética a 200 fotos: 0,59 para as 100 que seguem a regra e 0,54 para as 100 que não seguem, diferença pequena. A nota estética não se correlacionou com a medida da regra calculada por computador. Os autores concluem que a regra "parece ter papel pequeno, se algum" (E45). **[Fato, preferência]** Em escolha forçada, as pessoas preferiram o objeto de frente no centro do quadro (viés de centro, *center bias*) e o objeto virado de lado voltado para dentro do quadro (viés para dentro, *inward bias*) (E46). Foram objetos isolados em fundo simples, não cenas. A orientação do Airbnb de centralizar o assunto coincide (E32).

**[Fato, preferência; confiança baixa a média]** Uma tese de doutorado (seis experimentos, EUA) achou vistas preferidas diferentes para **objetos** (oblíqua e nivelada) e para **cenas** (de frente e mais de cima) (E47). Parte dos estímulos eram estruturas de arame.

**[Fato]** "Simples" tem dois sentidos com efeitos opostos. Num estudo com 249 anúncios e rastreamento do olhar, a **complexidade de características** (*feature complexity*: densidade de detalhe, isto é, cor, luminância e bordas) prejudicou a atenção à marca e a atitude; a **complexidade de design** (*design complexity*: elaboração do arranjo) ajudou (E48). **[Inferência]** "Limpar a foto" tem duas partes: reduzir detalhe solto, que os dados apoiam, e empobrecer o arranjo, que os dados não apoiam.

**[Fato, preferência]** Linhas horizontais e verticais foram preferidas a oblíquas em pinturas abstratas, e formas paralelas à moldura também (E50). Em capas de disco, a predominância de linhas **cardinais** (*cardinal*: horizontais e verticais) se associou a melhor desempenho de mercado, e dois experimentos mostraram mais tempo de escuta (E50). **[Fato]** Diagonais em logotipos e textos comunicam atividade e esforço; ajudam quando o contexto valoriza atividade e atrapalham quando valoriza passividade (E69). **[Inferência]** Manter as verticais do cômodo paralelas às bordas tem apoio indireto. **[Convenção]** "Verticais dão estabilidade, horizontais dão calma" é linguagem de manual; os estudos falam de preferência e facilidade de processamento, não medem calma. **[Convenção]** O efeito de desconforto da foto torta (*Dutch angle*) não tem experimento encontrado (E51).

**Formato.** [Fato] Não achei experimento que compare foto horizontal e vertical. [Convenção] O Airbnb recomenda horizontal porque a busca corta a capa em quadrado (CL-E36).

### 3.5 O que o estudo de fotos do Airbnb mediu em "composição"

É **um estudo só**, em pelo menos três versões (preliminar de cerca de 2017, manuscrito intermediário, artigo de 2022). As versões não contam como confirmações independentes. As tabelas do artigo publicado não foram lidas por ninguém neste projeto. Tudo abaixo vem da **versão preliminar**: 7.711 imóveis, 7 cidades dos EUA, janeiro de 2016 a abril de 2017 (E54, CL-E33).

**Definições, como o artigo define (E52, E53):**

| Nome no artigo | O que mede, nas palavras da versão preliminar | O que **não** mede |
|---|---|---|
| Dominância diagonal (*diagonal dominance*) | O quão perto a região-chave (*key region*) da imagem fica das duas diagonais do quadro | Não é "ter linhas diagonais" nem "fotografar de quina" |
| Regra dos terços (*rule of thirds*) | O quão perto o objeto-chave fica das quatro interseções das linhas de terço | — |
| Equilíbrio visual de intensidade (*visual balance intensity*) | Se a imagem tem objetos-chave simétricos em torno da linha central vertical | Não mede "arrumação" diretamente |
| Equilíbrio visual de cor (*visual balance color*) | Se as cores estão equilibradas entre os dois lados; o caso extremo é a simetria perfeita | — |
| Relação figura-fundo (*figure-ground relationship*) | Componente **separado** da composição: diferença de tamanho, cor e textura entre a região-chave e o fundo | — |

A região-chave é detectada por programa, não por pessoas. As fórmulas estão num apêndice que não abriu.

**[Fato, associação]** Na Tabela 8 da versão preliminar, a unidade é pontos percentuais de dias reservados para cada desvio-padrão do atributo, **na média de todas as fotos do anúncio**. Os quatro atributos de composição tiveram coeficientes positivos, entre 0,561 e 1,245; os de figura-fundo, entre 0,272 e 2,624 (E54). **Limites:** é associação; a média de todas as fotos não separa a capa; outro manuscrito do mesmo estudo traz outros números e outra ordem (CL-E55); são dados dos EUA de 2016 e 2017. **[Fato]** Ângulo, altura da câmera e distância focal **não foram medidos** em nenhuma versão lida.

**[Fato]** Na mesma versão, a regra dos terços **não diferiu** entre boas fotos de anfitrião e fotos de fotógrafo do Airbnb (E55). Os próprios autores avisam que os efeitos de composição mudam de contexto para contexto.

**Correção a uma leitura do estudo anterior.** O estudo de cor e luz diz que os atributos de composição, descritos como "ângulo e enquadramento", se associaram a mais dias reservados, e que isso é compatível com a parte "por ângulo" da direção da empresa. **A segunda metade precisa de ressalva:** o que foi medido é a **posição da região saliente dentro do quadro**, não o ângulo nem a posição da câmera (E52). **[Inferência]** A posição dentro do quadro se ajusta por corte. O atributo mais próximo de "foto frontal, centrada e arrumada" é a simetria esquerda-direita (E53). A hipótese dos autores de que a dominância diagonal dá sensação de amplitude **não foi medida** por eles.

**[Fato, associação, lido em dois resumos que divergem]** Um estudo independente (Nova York e São Francisco, 16 noites de festas de fim de ano) analisou a imagem que aparece na busca. Sala de estar e mais elementos de decoração na capa se associaram a taxa de reserva maior; quarto na capa, a menor; os efeitos de conteúdo foram maiores que os estéticos (E56). Os dois resumos trazem tamanhos diferentes e não comparáveis. Uso só a direção.

**[Fato, impressão declarada e intenção]** Em quatro experimentos on-line, fotos de estética profissional tornaram o destino mais atraente e elevaram a intenção de reserva em comparação com estética amadora (E68). O estudo não isola lente nem ângulo. É o melhor apoio medido à regra "o resultado tem de parecer fotografia profissional".

### 3.6 Luxo e minimalismo: o que se mediu, e em quê

Nenhum estudo encontrado mede luxo percebido de um **cômodo fotografado**. Tudo abaixo vem de produtos, marcas, vitrines e anúncios.

**A favor (com condições):**
- **[Fato, associação e impressão declarada, lido em resumo]** Numa análise de mais de 400.000 imagens de marcas e um experimento, o **status de marca percebido** (*perceived brand status*) caiu de forma consistente com a **complexidade de cor** (*color complexity*: quantidade e dissimilaridade de matizes). A **complexidade de bordas** (*edge complexity*) teve efeito em U: status mais baixo no nível moderado, mais alto nos níveis baixo e alto. O caminho proposto passa pela impressão de curadoria (*perceived visual curation*, o quanto a imagem parece intencional e profissional) e de exclusividade (E57).
- **[Fato, impressão declarada e comportamento]** Mais espaço entre os produtos expostos (*interstitial space*) fez o produto parecer mais bonito e a loja mais prestigiosa, e afetou vendas, em laboratório e em campo (E49). É exposição de produtos em loja, não foto de cômodo.
- **[Fato, associação cultural]** O espaço em branco (*white space*) em anúncios tem significado construído pela história da publicidade e hoje compartilhado (E60, CL-E49). É código aprendido, não lei.
- **[Fato, impressão declarada e clique]** A **distância espacial** (*spatial distance*) entre o produto e o observador sinalizou prestígio para marcas de luxo (E59).
- **[Fato, impressão declarada]** Pôr bens de luxo mais alto na página aumentou a preferência (E61). É posição na tela, não ângulo de câmera.

**Contra, ou com condição que nos atinge:**
- **[Fato, impressão declarada]** Consumidores associam estética simples a **custo de produção menor** e aceitam pagar menos pela versão simples, mesmo gostando igual das duas. A crença aparece mais quando as versões são comparadas lado a lado (E58).
- **[Fato]** Para marcas **populares**, o efeito da distância se inverte: quanto mais perto, melhor (E59). **[Inferência]** Um aluguel econômico e uma lanchonete de bairro estão mais perto do caso "popular".
- **[Fato]** Pouco espaço em branco aumenta a sensação de confinamento; muito espaço em branco só melhorou a atitude quando a imagem do produto era dinâmica (E60).
- **[Fato]** A assimetria, não a simetria, foi ligada a marca mais empolgante; não achei estudo que mostre simetria elevando luxo (E69).
- **[Convenção, contraponto de ofício]** Um fotógrafo trata "vazio demais" como defeito de lente aberta; outro trata espaço negativo equilibrado como recurso (E28, E32).

**[Preferência documentada]** O que os fotógrafos de arquitetura e design dizem fazer de diferente do anúncio comum: menos imagens, campo mais fechado, vista frontal de um ponto, câmera mais baixa, luz natural com lâmpadas apagadas (E23, E25, E28). **[Fato]** O roteiro do Airbnb para imóveis de luxo **não** confirma câmera mais baixa nem lente mais fechada; pede mais frontais, mais fotos verticais e mais vinhetas de detalhe (E31). **[Hipótese]** "Menos objetos" e "mais vazio" como marca de luxo não aparecem como regra escrita em nenhuma fonte de ofício lida.

**[Inferência]** "Minimalismo = luxo" é associação cultural com apoio parcial. Funciona melhor quando a imagem parece curada e quando o que se vende já é visto como de prestígio. Para um imóvel simples, esvaziar a cena pode ser lido como "barato" em vez de "exclusivo". O achado mais aproveitável é o de cor: menos matizes diferentes. Ele conversa com a decoração neutra já aprovada na empresa, mas vem de imagens de marcas.

### 3.7 Comida: ângulo, porção e luz

**[Fato, comportamento, lido em resumo]** Na Bélgica, consumidores escolheram menos comida não saudável ao ver fotos na **perspectiva de cima** (*top perspective*) do que na **perspectiva do comensal** (*diner's eye perspective*, que imita quem está sentado à mesa). O mecanismo proposto: ver a comida de cima é menos familiar, o que reduz a **vividez do produto** (*product vividness*) e a vontade de gratificação imediata (E70). O resumo não diz o que ocorre com comida saudável. Não vi amostras nem tamanhos de efeito.

**[Fato, impressão declarada, confiança baixa]** Uma monografia de graduação (EUA, 2017, quatro experimentos) relata que fotos em ângulo de três quartos para baixo foram mais bem avaliadas em sabor percebido, atratividade e vontade de comer; fotos de cima passaram imagem de marca moderna (E71). Sem revisão por pares; só o resumo foi lido.

**[Fato, impressão declarada e consumo]** Com pratos **reais** diante da pessoa, a comida empilhada foi percebida como porção menor que a espalhada: a área visível serve de atalho para o tamanho (E72). **[Inferência]** Uma foto de cima de comida empilhada pode fazer a porção parecer menor do que é. Ninguém mediu isso em foto. **[Fato]** Em três experimentos on-line com um só prato, a orientação com os elementos apontando para longe do observador foi preferida e elevou a disposição a pagar (E73). É rotação do prato no plano da foto, não altura da câmera.

**[Convenção]** O guia do iFood (publicado em 20/05/2026): 45° é "o mais versátil" e imita quem está à mesa; 90° é "ideal para pizzas, bowls, açaí e pratos em travessas"; o ângulo lateral destaca altura e camadas, para hambúrguer artesanal, sanduíche e crepe. O critério do guia é priorizar a foto que mostra o produto "do jeito mais próximo de como ele chega ao cliente" (E74). Três outras plataformas e uma escola de culinária repetem a mesma divisão (E75). **[Inferência]** A regra decorre de geometria simples: mostra-se a face que contém a informação do prato. Ninguém testou o cruzamento ângulo × tipo de prato.

**[Convenção]** Enquadramento: prato inteiro, no centro, com folga, fundo neutro, sem enfeite que confunda o que vem no pedido; o iFood orienta proporção 4:3 (E76, E77). Uma plataforma estrangeira pede que o item ocupe de 50% a 70% do quadro; o iFood não dá esse número (E77). **A conferir:** o guia do iFood cita "300 x 275 pixels", que não é 4:3; pode ser o tamanho da miniatura (E76).

**[Convenção, com explicação física]** Luz de janela entrando de lado destaca textura e volume; luz frontal e flash achatam; contraluz dá brilho a líquidos e caldas, mas com câmera baixa a fonte de luz entra no quadro e estoura (E78, CL-E44). **[Fato]** O brilho depende da posição da câmera em relação à luz; por isso ângulo e luz são escolhidos juntos na captura.

**[Mito, para fins de venda]** Os percentuais de aumento de vendas divulgados pelas plataformas são autodeclarados e sem método público (E79, CL-E51). Não servem de promessa.

**De uma foto só.** [Fato] O limite é o mesmo dos cômodos. De uma foto a 45° sai um corte mais fechado ou outro formato; não sai a vista de cima. De uma foto de cima não sai a lateral do hambúrguer: as camadas não foram fotografadas. Gerar esse lado é inventar altura, recheio e porção, o que as regras das plataformas vedam (E14, E15, E18).

### 3.8 Ligação com o estudo de luz

**[Fato]** Não há estudo que cruze ponto de vista e direção da luz em foto de interior ou de comida (E63). O que existe são achados separados que se tocam:

- **[Fato, percepção básica; lido só em trecho de busca]** O sistema visual presume que a luz vem de cima, com leve desvio para a esquerda, ao ler relevo (E64). **[Fato]** A percepção da iluminação de um objeto em foto depende de brilhos e sombras (E65).
- **[Fato, sala virtual]** Teto e paredes mais claros aumentam a altura percebida (E66); paredes laterais claras, a largura (CL-E20). **[Fato, sala real]** Luz nas paredes, no nível mais alto, ganhou em amplitude; luz indireta no nível mais baixo, em relaxamento e privacidade (CL-E26). Esses estudos têm observador parado; não variam o ponto de vista.
- **[Fato, tela e realidade virtual]** Janelas maiores na imagem aumentaram a amplitude percebida (*perceived spaciousness*) (E67).
- **[Fato, associação]** No estudo do Airbnb, brilho médio, dispersão do brilho e composição entram na mesma conta, mas **nenhuma interação entre luz e composição foi testada** (E54, CL-E33).

**[Convenção]** No ofício de imóveis: manter a janela muito clara a mais de 45° do centro da foto e abrir as cortinas; "as sombras naturais dos objetos transmitem profundidade" (E29). A plataforma pede luz natural, sem flash, e várias exposições quando há janela no quadro (E30). **[Preferência]** No trabalho de revista, aceita-se a janela no quadro com as lâmpadas apagadas (E23).

**[Inferência, síntese das notas; nenhuma fonte compara as três posições em interiores]**
- **Janela atrás da câmera:** luz frontal, poucas sombras, nenhuma janela estourada, pouco relevo.
- **Janela de lado:** sombra lateral e relevo. É a posição em que "luz e sombra" aparecem.
- **Janela na frente:** contraluz, janela estourada e interior escuro numa exposição só.

**[Inferência]** Há um conflito prático: a vista frontal simétrica, preferida pelo ofício de design, aponta direto para a janela quando ela está na parede do fundo, contra a regra dos 45°.

**[Inferência]** A foto recebida já fixou a posição em relação à janela e a hora do dia. O corte pode tirar do quadro uma janela estourada ou um canto escuro, o que reduz a dispersão do brilho na imagem (a medida de CL-E33, que não diz onde estão as sombras). Mudar a direção da luz ou das sombras não é correção: é refazer a iluminação.

**[Inferência, não testada com pratos]** Em foto de comida feita de cima, o "em cima" que o cérebro usa é o topo da imagem. Sombras caindo para a base do quadro combinam com o pressuposto de luz vinda de cima. Girar a foto de cima no próprio plano é operação que conserva todos os objetos. Vira o teste T7.

### 3.9 Regras de plataforma e lei, na medida em que tocam a câmera

- **[Fato]** O Airbnb pede a remoção de conteúdo em que IA ou outra tecnologia digital tenha sido usada para editar falhas, esconder danos, acrescentar comodidades ou atributos que não são do anúncio, ou deturpá-lo de outro modo (E13). A página não cita corte, perspectiva nem extensão de quadro pelo nome.
- **[Fato]** O guia do iFood de 20/05/2026 permite imagem de IA desde que marcada como ilustrativa, recomenda foto real e trata brilho, contraste, saturação leve, nitidez e corte como edição básica (E14). O comunicado de 29/01/2026 já está no estudo de cor e luz (CL-E53). Segundo nota reproduzida pela imprensa em 2025, a imagem melhorada ou gerada só vale se representar de forma coerente o produto entregue (E15).
- **[Fato]** O Código de Defesa do Consumidor proíbe publicidade capaz de induzir a erro, inclusive por omissão, e põe o ônus da prova em quem a patrocina (E16). **[Inferência, a confirmar com advogado]** Um corte que esconda de forma sistemática um dado essencial (por exemplo, que o quarto não tem janela) pode enganar por omissão.
- **[Fato, lei estrangeira, texto lido em reprodução de terceiro]** Uma lei da Califórnia sobre fotos de imóveis à venda trata ângulo, endireitamento e corte como ajuste comum, e acrescentar, remover ou mudar elementos como alteração a divulgar (E17). Não vale no Brasil; serve para traçar a linha.
- **[Inferência]** Corte, nivelamento e correção de verticais ficam do lado do ajuste. Estender o quadro e gerar outro ponto de vista ficam do lado da alteração.

---

## 4. Aplicação prática

**Como ler as tabelas.** "Natureza" diz se a linha é fato, convenção ou preferência. "Luz que pede ou revela" liga ao estudo de cor e luz. "Da foto existente" usa quatro respostas: **Corte** (sai por corte, com perda de resolução), **Nivelar** (giro no plano da foto), **Endireitar** (correção de verticais; conserva os objetos, mas **está fora do método atual**) e **Foto nova** (só com outra foto real; por IA seria refazer a imagem e inventar partes).

### 4.1 Uma tabela por escolha

**(1) Altura da câmera**

| Opção | O que passa | Natureza | Luz que pede ou revela | Da foto existente |
|---|---|---|---|---|
| Peito, 1,2 a 1,5 m, nivelada | Visão "realista" (palavra da plataforma); padrão do ofício | [Convenção] E20, E21 | Funciona com qualquer luz; mostra tampos e piso sem exagero | Foto nova. A altura real não muda por edição |
| Segue o móvel: 40 a 60 cm acima da bancada ou da cama | Mostra o tampo sem virar vista de cima | [Convenção], fonte única, E22 | Revela o que está sobre a bancada e os reflexos dela | Foto nova |
| Baixa, 0,8 a 0,9 m | "Arquitetura"; móveis em escala. Talvez cômodo maior | [Preferência] E23; [Fato em realidade virtual] E43 | [Inferência] Superfícies horizontais ficam mais de perfil; o reflexo da janela em piso e tampo brilhantes cresce. Pede teto e paredes claros (E66, CL-E20) | Foto nova |
| Olhos, 1,5 a 1,7 m, inclinada para baixo (o hábito amador) | Verticais abrem; aparência de foto casual | [Convenção] E24 | Mostra muito piso e tampos; o que estiver ali fica em evidência | A inclinação: Endireitar. A altura: não muda |
| Olhos, nivelada | Nota de confiança maior, medida com rostos | [Fato, alcance reduzido] E39 | — | Foto nova |
| "Câmera baixa = luxo" | — | **[Não comprovado]** para cômodos: E36 contra E37, E38, E31 | — | — |

**(2) Frontal ou de canto**

| Opção | O que passa | Natureza | Luz que pede ou revela | Da foto existente |
|---|---|---|---|---|
| Frontal, um ponto de fuga | "Estática, levemente monumental", "elegante"; mostra o desenho do cômodo. Esconde a planta | [Preferência] E25; a plataforma pede mais frontais que em ângulo, E26 | Se a janela está na parede do fundo, vira contraluz (E29). Melhor com janela lateral | Foto nova. Só um giro pequeno sai por Endireitar quando a foto já está quase de frente |
| De canto, dois pontos de fuga | Volume; mostra como os espaços se ligam | [Convenção] E25 | Costuma pôr a janela de lado: sombra lateral e relevo. Luz nas paredes ajuda a amplitude (CL-E26, sala real) | Foto nova |
| Meio-termo entre os dois | Indecisão; erro apontado pelo ofício | [Convenção] E25 | — | — |
| "Frontal parece menor" ou "de canto parece maior" | — | **[Não comprovado]**: fontes se contradizem, sem teste | — | — |
| Simetria esquerda-direita no quadro | Associada a mais dias reservados numa versão preliminar | [Fato, associação] E53, E54 | Luz desigual entre os lados quebra a simetria de claridade | Corte (parcial): centralizar o que já é simétrico |

**(3) Linhas verticais**

| Opção | O que passa | Natureza | Luz que pede ou revela | Da foto existente |
|---|---|---|---|---|
| Verticais paralelas às bordas | Foto de ofício; preferência por linhas retas e paralelas à moldura | [Convenção] E24; [Fato, apoio indireto] E50 | Não depende da luz | **Endireitar (fora do método atual).** Hoje o pedido do Padrão 02 manda o gerador corrigir a inclinação |
| Horizonte reto | Idem | [Convenção] E20 | — | Nivelar (perde os cantos) |
| Verticais convergentes | "O sinal mais comum" de foto ingênua, segundo o ofício. Desconforto nunca medido | [Convenção] E24, E51 | — | — |
| Correção forte | Objetos alongados ou achatados; muita borda perdida | [Fato] E03 | Janela ou luminária na borda esticada chama atenção [Inferência] | Limite da operação |

**(4) Distância focal e campo de visão**

| Opção | O que passa | Natureza | Luz que pede ou revela | Da foto existente |
|---|---|---|---|---|
| Ultra-angular do celular, 13 mm | Cômodo mais fundo do que é; bordas esticadas | [Fato] E10, E12, E42 | [Inferência] Pega janela e cantos escuros na mesma foto: brilho muito disperso (CL-E33) | Já vem assim. Corte no centro tira a borda esticada, com 29% dos pontos para chegar a 24 mm |
| 16 a 24 mm | Planta e ligação entre cômodos | [Convenção] E27 | — | Abrir o campo é invenção. Foto nova |
| Câmera principal, cerca de 26 mm | Composição mais limpa; limite fechado da faixa profissional | [Fato] E11; [Convenção] E27 | — | É o ponto de partida comum |
| 35 a 50 mm | Detalhe, estilo, comodidades | [Convenção] E27 | Tolera mais sombra (CL-R2) | Corte, com 55% a 27% dos pontos |
| "Compressão" de lente longa | Planos mais juntos | [Fato] E01 | — | Foto nova: é outra posição de câmera, mais recuada |

**(5) Quanto de teto e de piso**

| Opção | O que passa | Natureza | Luz que pede ou revela | Da foto existente |
|---|---|---|---|---|
| Móveis no terço central do quadro | Padrão da plataforma | [Convenção] E21, E32 | — | Corte |
| Menos teto | Atenção nos móveis; "sem teto demais" | [Preferência] E32 | Tira luminárias acesas e manchas de luz do teto | Corte |
| Mais teto claro visível | Altura percebida maior, se teto e paredes forem claros | [Fato, sala virtual] E66 | Teto e paredes claros e iluminados | Só o que já está na foto. Estender é invenção |
| Faixa de piso ou tapete no primeiro plano | "Realça volume" | [Preferência] E32 | Piso brilhante mostra o reflexo da janela | Corte (manter a faixa que existe) |
| Fazer o pé-direito parecer maior ao endireitar | — | Risco de fidelidade, E03 | — | Não fazer |

**(6) Distância da câmera**

| Opção | O que passa | Natureza | Luz que pede ou revela | Da foto existente |
|---|---|---|---|---|
| Câmera longe dos móveis | Menos "efeito aquário"; proporções mais calmas | [Convenção] E28 | — | Foto nova |
| Câmera perto do primeiro plano com lente aberta | Primeiro plano enorme, fundo distante | [Fato] E01, E10 | — | Já vem assim; Corte atenua |
| Distância como sinal de prestígio | Vale para marca de luxo; para oferta popular, perto é melhor | [Fato, produtos] E59 | — | Corte aproxima; afastar pede Foto nova |
| Passar do batente da porta | Batente no quadro "faz o cômodo parecer menor" | [Convenção] E32 | — | Corte, se o batente está na borda |

**(7) Vista geral ou detalhe**

| Opção | O que passa | Natureza | Luz que pede ou revela | Da foto existente |
|---|---|---|---|---|
| Vista geral | O espaço que se contrata; legibilidade | [Convenção] E32 | Luz uniforme ajuda a ler (clareza em CL-E26) | Corte, se a original é aberta |
| Plano médio | Composição mais limpa | [Convenção] E27 | — | Corte |
| Vinheta de detalhe | "Intimidade" (palavra do roteiro de luxo) | [Convenção] E32 | Luz lateral e sombra dão textura; é onde a sombra cabe melhor (CL-R2) | Corte, com limite de resolução. Detalhe de outro ângulo: Foto nova |
| Só uma imagem "que dá conta de tudo" | "Dilui a imagem" | [Preferência] E28 | — | — |

**(8) Ordem e quantidade de fotos**

| Opção | O que passa | Natureza | Luz que pede ou revela | Da foto existente |
|---|---|---|---|---|
| Três distâncias por cômodo (aberta, média, fechada) | Cobertura completa | [Convenção] E32 | Fotografar cada cômodo na hora da sua melhor luz (E30) | Corte dá as três a partir de uma aberta, com perda de resolução |
| Capa com a sala e a decoração | Associada a mais reservas num estudo de duas cidades dos EUA | [Fato, associação] E56, CL-E34 | — | Escolha entre fotos que existem |
| Capa pensada para o corte quadrado da busca | Assunto inteiro na miniatura | [Convenção] E32, CL-E36 | — | Corte |
| Sequência "ideal" de fotos | — | **Sem regra documentada.** Só se sabe que o Airbnb agrupa por cômodo | — | — |

Escolher capa e ordem ainda não faz parte do serviço da empresa; é decisão do dono (seção 6).

### 4.2 Tabela combinada: posição da câmera × luz × sensação

"Base" separa o que foi medido do que é costume. Nenhuma linha de cômodos foi medida em foto de anúncio.

| Posição da câmera | Luz | Impressão provável | Base | Risco ou limite |
|---|---|---|---|---|
| Frontal, nivelada, janela na parede lateral | Lateral: sombra de um lado, relevo | Ordem, elegância, sobriedade | [Preferência] E25; [Convenção] E29; simetria [associação] E53 | Um lado mais escuro aumenta a dispersão do brilho (CL-E33). É a combinação mais próxima da direção da empresa; pede T5 e CL-R2 |
| Frontal, nivelada, janela na parede do fundo | Contraluz | Claridade e vista, se bem exposta | [Convenção] E29, E30 | Janela estourada e interior escuro numa exposição só |
| De canto, janela numa das paredes vistas | Lateral, com luz batendo nas paredes | Volume; amplitude | [Convenção] E25; amplitude por luz nas paredes [Fato, sala real] CL-E26 | Não medido em foto |
| Qualquer posição, janela atrás da câmera | Frontal, uniforme | Clareza; leitura fácil; pouca modelagem | [Inferência] de E29; clareza [Fato, sala real] CL-E26; brilho médio [associação] CL-E33 | Foto "chapada"; vai contra a parte "sombra" da direção |
| Baixa (0,8 a 0,9 m), nivelada | Teto e paredes claros | Cômodo um pouco maior; ar de arquitetura | [Fato, realidade virtual] E43; [Fato, sala virtual] E66; [Preferência] E23 | Corta pés de móveis; mostra a parte de baixo de bancadas; reflexo forte em piso brilhante |
| Olhos, inclinada para baixo | Qualquer | Foto casual; verticais abertas | [Convenção] E24 | É o defeito mais comum da foto recebida |
| Plano fechado de detalhe | Lateral, com sombra | Intimidade, textura, cuidado | [Convenção] E32, E29 | Não mostra o espaço; não serve de capa |
| Plano médio à noite | Luz indireta baixa e quente | Relaxamento, privacidade, aconchego | [Fato, sala real] CL-E26, CL-E27 | É a luz do lugar, não ajuste do arquivo. Cores de lâmpadas misturadas mancham a parede (CL-E37) |
| Ultra-angular, 13 mm | Janela e cantos escuros juntos | Cômodo mais fundo do que é | [Fato] E42, E10 | Risco de decepção (E44, CL-E35); bordas esticadas |
| **Comida:** 45° | Lateral ou contraluz lateral | Vontade de comer; volume e um pouco de brilho | [Fato, um artigo e uma monografia] E70, E71; [Convenção] E74, E78 | Prato muito plano perde o desenho |
| **Comida:** de cima, 90° | Lateral rasante, vinda do topo do quadro | Organização; marca moderna; menos vívida | [Convenção] E74; [Fato] E70, E71; luz de cima [Inferência] de E64 | Esconde altura; porção empilhada parece menor (E72) |
| **Comida:** de lado, 0° | De lado, com cartão branco do outro lado | Altura, camadas, recheio | [Convenção] E74, E78 | Prato plano vira uma linha |
| **Comida:** ângulo baixo | Contraluz | — | [Convenção] E78 | A fonte de luz entra no quadro e estoura |
| **Comida:** qualquer ângulo | Flash frontal | Chapada, sem relevo | [Convenção] E78, CL-E44 | A edição não muda a direção da luz |

### 4.3 Em que "luxo" e "minimalismo" podem se apoiar com honestidade

**Pode-se dizer, com a base indicada:**
1. **Aparência profissional.** Estética profissional elevou atratividade e intenção de reserva em experimentos (E68). Nivelar e deixar as verticais retas é o sinal de ofício mais consensual (E20, E24).
2. **Impressão de curadoria.** O caminho medido para status passa por a imagem parecer intencional (E57). [Inferência] Centralizar, alinhar e repetir o mesmo padrão em todas as fotos do anúncio trabalha nisso.
3. **Menos cores diferentes na imagem.** Foi o sinal mais consistente de status, em imagens de marcas (E57). Coincide com a decoração neutra aprovada. Em cômodo, só se obtém por corte e pela escolha das peças soltas; a cor do imóvel não muda.
4. **Menos detalhe solto, sem empobrecer o arranjo** (E48). A câmera só oferece o corte para isso.
5. **Um pouco de espaço em volta do assunto**, como código cultural de prestígio (E49, E60, CL-E49). Não há quantidade ideal medida.
6. **Plano de detalhe com luz lateral**, como recurso de intimidade (E32). É convenção.

**Não se pode dizer:**
- Que câmera baixa passa luxo num cômodo. **[Não comprovado]** (E36 a E38, E31, E40).
- Que mais vazio é sempre mais luxo. O simples também é lido como barato (E58), e para oferta popular a proximidade funciona melhor (E59).
- Que mais sombra passa luxo. Nunca foi medido (estudo de cor e luz, seção 3.5), e a dispersão do brilho se associou a menos reservas numa versão preliminar (CL-E33).
- Que simetria passa luxo. Não achei estudo (E69).
- Que qualquer dessas escolhas aumenta reservas ou pedidos.

**Quando a recomendação falha.** Imóvel simples e pequeno: esvaziar e afastar pode parecer "barato" ou frio. Cômodo pequeno: campo fechado não mostra o espaço e campo aberto engana no tamanho. Janela na parede do fundo: a frontal vira contraluz.

### 4.4 Comida: ângulo por tipo de prato, enquadramento e luz

| Tipo de prato | Ângulo | Luz | Enquadramento | Base |
|---|---|---|---|---|
| Pizza, bowl, açaí, salada, sopa, travessa, combo arrumado | De cima (90°) | Janela de lado, rasante; na foto final, a luz vindo do topo do quadro | Prato inteiro, no centro, com folga | [Convenção] E74, E75; luz [Inferência] E64 |
| Prato executivo, porção com volume, sobremesa; e quando há dúvida | 45° | Janela de lado ou um pouco atrás | Idem | [Convenção] E74; [Fato, base fina] E70, E71 |
| Hambúrguer artesanal, sanduíche, crepe, bolo em camadas, bebida | De lado (0°) ou pouco acima | Janela de lado e cartão branco do lado oposto | Mostrar altura e recheio; se o guia pede, na embalagem de entrega | [Convenção] E74, E75 |
| Bebida, caldo, calda | 45° ou mais alto | Contraluz ou contraluz lateral | Câmera alta o bastante para a fonte de luz não entrar | [Convenção] E78 |

**Regras de quadro.** [Convenção] Proporção 4:3 no iFood; fundo neutro; um item por foto; sem ingrediente solto que não vem no pedido; não esticar a foto para caber, cortar (E76, E77). Não chegar tão perto que não se entenda a porção (E75).

**Da foto existente.** Corte para 4:3 e para centralizar: sim. Girar a foto de cima para a luz ficar no topo: sim, é teste (T7). Trocar o ângulo: não; pede foto nova. Mudar a direção da luz: não.

**Tensão com o que a empresa faz.** [Inferência] A vista de cima é a mais fácil de fotografar e a mais comum em foto amadora. A melhor evidência disponível diz que ela é a menos vívida (E70). Para pratos que não são planos, vale pedir a foto a 45° ao restaurante.

### 4.5 Guia curto para pedir fotos melhores (proposta, aguardando decisão do dono)

Tudo aqui é [Convenção] de ofício e de plataforma, salvo onde indicado. O guia iria ao cliente como **texto de mensagem**, nunca dentro de imagem. Não promete resultado.

**Para o anfitrião (cada cômodo):**
1. Use a câmera normal do celular (1x). Não use a ultra-aberta (0,5x): ela estica as bordas e faz o cômodo parecer maior do que é (E10, E11, E42).
2. Segure o celular deitado, na altura do peito (E21).
3. Deixe o celular reto, sem apontar para baixo nem para cima. Ligue a grade da câmera e alinhe uma porta ou quina com a linha vertical (E20).
4. Faça de dia, com cortinas abertas e flash desligado (E30).
5. Fique com a janela **de lado**. Evite apontar direto para ela (E29).
6. Faça três fotos de lugares diferentes: da porta; de frente para a parede principal, bem no meio; e de um canto (E26, E32).
7. Faça também uma de mais perto e uma de um detalhe bonito (E32).
8. Se o cômodo tem lâmpadas, faça uma versão com elas acesas e outra apagadas (CL-E37).
9. Mande os arquivos originais, sem filtro e sem corte.

**Por que três lugares:** cada posição real vira base de edição fiel. É o único jeito de entregar "perspectivas diferentes" sem inventar nada (E01, E04).

**Para o restaurante (cada prato):**
1. Monte o prato como ele chega ao cliente (E74).
2. Ponha o prato perto de uma janela, com a luz entrando de lado. Flash desligado (E78).
3. Ponha uma folha branca do lado oposto à janela, para clarear a sombra (E78).
4. Fundo liso e neutro; nada em volta que não venha no pedido (E76, E77).
5. Faça três fotos: de cima; a 45°, como quem está sentado; e de lado, na altura do prato (E74).
6. Prato inteiro no quadro, no meio, com folga em volta. Câmera em 4:3. Chegue perto com o corpo, sem zoom (E76).
7. Mande os arquivos originais, sem filtro.

**Limite:** quem não tem janela de dia fará a foto com lâmpada; o guia do iFood sugere luz lateral a cerca de 50 cm e cartão branco (E78).

### 4.6 Testes propostos (nenhum foi executado)

O protocolo de medida é o CL-R10 do estudo de cor e luz: uma versão por pessoa, mesmo tamanho e tempo, perguntas separadas em escala de 1 a 7, registro de quantas pessoas viram cada versão. Comportamento se mede à parte, com autorização do cliente. Uma versão que esconde um defeito fica fora, mesmo se agradar mais.

| Teste | Pergunta | O que varia | O que se mede | Precisa de |
|---|---|---|---|---|
| T1 · Corte | O corte muda a impressão sem perder leitura? | Mesma foto: original aberta, plano médio, detalhe | Sofisticação; facilidade de ver móveis e limites; amplitude; confiança | Só fotos já recebidas, com autorização |
| T2 · Verticais (**fora do método atual; só com ordem do dono**) | Quanto custa endireitar por cálculo, e quanto o gerador preserva ao corrigir a inclinação? | Mesma foto: original; endireitada por cálculo em 5°, 10° e 15°; saída do gerador | Área perdida; nitidez nas partes esticadas; contagem e posição de janelas, portas, tomadas, luminárias e puxadores | Decisão do dono |
| T3 · Limite do gerador (medição, não produção) | O gerador em uso preserva objetos numa mudança pequena de vista? | Uma foto de teste que não seja de cliente; deslocamento pequeno pedido | Lista de aceitação da seção 4.7; brilhos e reflexos | Decisão do dono. Contraria três regras fixas se virar produção |
| T4 · Altura | A altura muda amplitude, luxo e confiança? | Fotos reais do mesmo cômodo a 0,9, 1,2 e 1,5 m, niveladas, mesma luz | Amplitude; sofisticação; confiança | Fotos novas (cômodo de teste) |
| T5 · Frontal ou canto, com a janela | Qual passa mais sofisticação sem perder leitura? | Fotos reais: frontal e de canto, janela de lado | Sofisticação; leitura do espaço; amplitude | Fotos novas |
| T6 · Ângulo do prato | 45° ou de cima? | Mesmo prato, mesma luz, dois ângulos | Vontade de comer; tamanho da porção percebido; "que prato é este?" | Fotos novas; para pedidos, alternar períodos (CL-R10, passo 3) |
| T7 · Luz no topo | Girar a foto de cima melhora a leitura do relevo? | Mesma foto de cima, girada para a luz vir do topo ou da base | Relevo percebido; apetite | Fotos já recebidas |
| T8 · Guia | O guia melhora as fotos que chegam? | Antes e depois de enviar o guia | Parcela de fotos niveladas, em 1x, com janela de lado | Decisão do dono sobre o guia |
| T9 · Vazio | Mais espaço em volta parece "exclusivo" ou "barato"? | Mesma foto: corte fechado e corte aberto. Mostrar uma versão por pessoa, e depois repetir lado a lado | "Parece caro?"; "parece bem cuidado?"; confiança | Fotos já recebidas. E58 prevê diferença entre ver sozinho e ver lado a lado |

### 4.7 Conferência de qualquer imagem em que a câmera "mudou"

Vale para a saída do gerador, inclusive quando ele só corrige a inclinação.
1. Pôr a imagem ao lado da original, numa imagem só.
2. Contar e localizar o que é fixo: janelas, portas, tomadas, interruptores, luminárias, puxadores, rodapés.
3. Conferir a proporção do cômodo e o pé-direito: não podem parecer maiores.
4. Conferir a textura do piso e das bancadas: o desenho não pode ter mudado.
5. Conferir janelas, espelhos e brilhos: o reflexo tem de bater com a original.
6. Em comida: ingredientes, quantidade, altura e recipiente.
7. Se algo fixo mudou, a imagem não serve para anúncio (E13, E16).
8. Guardar a original e o registro do que foi feito. É a prova de que a imagem corresponde ao real (E16).

---

## 5. Método e fontes

### 5.1 Como este relatório foi feito

Síntese de três arquivos de notas de pesquisa, de 25 e 26/12/2026: *evidência científica sobre ponto de vista* (códigos P01 a P32), *ofício da fotografia de interiores* (E01 a E16 das notas) e *reenquadrar uma foto e comida* (E01 a E23 das notas). Li os três por inteiro. Li por inteiro a versão 2.0 do estudo de cor e luz. Do parecer corrigido, li a abertura, a lista de achados e o registro de correções; as lições dele usadas aqui são as que o pedido deste estudo resumiu. **Não reabri nenhuma fonte externa.** Toda citação depende da leitura que os pesquisadores registraram. Refiz as contas de campo de visão, esticamento e custo do corte. Conferi no repositório três pontos: as palavras do dono em 23, 24 e 25/12/2026, a linha de câmera do pedido do Padrão 02 e o cabeçalho da ferramenta de endireitar.

**Lições do parecer aplicadas.** Cada variável medida está definida como o artigo a define, com o termo em inglês. Versões do mesmo estudo ficam juntas e contam como uma. País, unidade e resultado medido acompanham cada número. Associação, preferência, impressão declarada e comportamento estão separados. O grau de leitura de cada fonte está declarado. Nenhum percentual serve de argumento de venda.

**Independência.** A faixa "4 a 5 pés" de altura aparece em três páginas de ofício sem origem comum declarada; conta como uma convenção. Os dois roteiros do Airbnb compartilham texto. As três versões do estudo do Airbnb são um estudo.

### 5.2 Registro das buscas (feitas pelos pesquisadores, 25 e 26/12/2026)

**Evidência científica.** Buscador web em inglês e português, mais OpenAlex, Semantic Scholar, Crossref e RePEc por título ou DOI. Consultas principais: definições de composição no estudo do Airbnb; meta-análise e réplica do ângulo de câmera; ângulo em foto de comida e intenção de compra; o estudo clássico de 1992; grande-angular e tamanho percebido em imóveis; teste empírico da regra dos terços; espaço em branco e luxo; foto de capa no Airbnb; base perceptiva da prática fotográfica; fotos de imóveis enganosas; ângulo holandês; perspectiva de cima e do comensal; ângulo baixo e status; simplicidade visual e luxo; estudos brasileiros de ângulo em comida e de fotos de anúncio; hotel e grande-angular; formato retrato e paisagem; efeito oblíquo e horizonte torto; luz vinda de cima; distância espacial e luxo; réplica de verticalidade e poder; altura dos olhos e tamanho de salas; revisão sistemática de ângulo vertical; ângulo de 0, 45 e 90 graus e sabor; comida empilhada ou espalhada; e cerca de 30 consultas por título. **Não consultados:** PsycINFO, Catálogo de Teses da CAPES, SciELO e anais da ANPAD.

**Ofício de interiores.** Busca na web, resultados dos EUA, em inglês e português: dicas de foto do Airbnb; altura da câmera e verticais; fotografia imobiliária contra fotografia de arquitetura; perspectiva depende da distância; posição em relação à janela; grande-angular e orientação de órgãos de defesa do consumidor; fontes em português; Zillow; Booking. Uma só fonte útil em português, com conflito de interesse. Nenhuma fonte brasileira original. Livros de fotografia de arquitetura e entidades profissionais não foram consultados.

**Reenquadramento, IA, regras e comida.** Política de fotos do Airbnb e IA; regras do iFood para fotos e IA; síntese de nova vista e testes de 2025 e 2026; complemento de múltiplos ângulos; guias de foto do iFood, Uber Eats, DoorDash e Deliveroo; correção de perspectiva em editores; lei da Califórnia sobre imagem alterada; controle de câmera em editores por IA; luz e brilho em foto de comida; ângulo de câmera e sabor; extensão de quadro.

**Critérios de seleção.** Preferência por experimentos revisados por pares, documentação técnica, texto de lei e orientação oficial de plataforma. Convenções de ofício entram identificadas. Fontes comerciais entram com aviso. Trabalhos de graduação entram com confiança baixa. Descartadas: uma página de portfólio com tradução ruim e uma sobre renderização.

### 5.3 Material inacessível (registrado pelos pesquisadores)

- Artigo publicado do estudo do Airbnb (*Management Science*, 2022), seu apêndice e a tese da primeira autora.
- Texto completo de: o estudo de percepção de lentes de 2012; o estudo de 1989 sobre distância percebida e área de visão; os clássicos de ângulo de câmera; o estudo de luxo e verticalidade; o estudo da capa (dois resumos divergentes); o estudo de status e complexidade visual; o estudo de distância e prestígio; o artigo belga sobre perspectiva em foto de comida; a monografia de 2017.
- Documentação da Adobe e capítulo da DxO sobre correção de perspectiva e de volume; texto oficial da lei da Califórnia; Termos e política de imagens do iFood (atrás de login); páginas do Zillow, Booking, 99Food, Sebrae e Tecnoblog; artigo de conferência de 2022 sobre ângulo de câmera e apresentação de produto.

### 5.4 Grau de leitura das fontes-chave

| Fonte | Leitura registrada |
|---|---|
| Estudo do Airbnb, versão preliminar | Parcial: seções 2.2.1 e 2.2.3, Tabelas 6, 7 e 8, nota 6 |
| Estudo do Airbnb, artigo de 2022 | Só resumo; tabelas não lidas por ninguém |
| Estudo da capa (2023) | Dois resumos, que divergem |
| Regra dos terços (2014); confiança e ângulo (2018); altura dos olhos (2021); claridade e altura (2011); efeito oblíquo (2000); réplica de verticalidade (2019); joias (tese) | Parcial |
| Clássicos de ângulo (1992, 2005, 2010); luxo e verticalidade (2012); lentes e percepção (2012); centro e para dentro (2008); complexidade (2010); espaço entre produtos (2016); espaço em branco (2006, 2024); status e complexidade (2026); simples e barato (2025); distância e prestígio (2021); posição na página (2021); perspectiva em comida (2021); monografia de 2017; porção (2017); orientação do prato (2015); quartos de hotel (2025) | Só resumo |
| Luz vinda de cima; orientações do Zillow, Booking e Sony; pesquisa de portal britânico | Só trecho de busca |
| Documentos de geometria (enciclopédia, OpenCV, darktable); artigos de 2025 e 2026 sobre edição por IA | Parcial, trechos citados |
| Airbnb, regras de precisão do anúncio; iFood, guia de 20/05/2026; Deliveroo; DoorDash (central de ajuda); Código de Defesa do Consumidor | Integral nos trechos citados |
| Roteiros do Airbnb para fotógrafos; páginas de ofício | Parcial, por ferramenta que devolve trechos; frases a conferir na página antes de citar em público |

### 5.5 Tabela de evidências

**T** = confiança na transcrição do que a fonte diz. **A** = confiança na aplicação ao caso da empresa. Leitura: integral, parcial, resumo ou trecho de busca.

| Código | Afirmação | Fonte e local exato | O que mostra | Limite ou contraponto | Confiança e motivo |
|---|---|---|---|---|---|
| E01 | A perspectiva depende só da posição da câmera; cortar equivale a lente mais longa no mesmo lugar | Wikipedia, "Perspective distortion (photography)", introdução e exemplo. [Link](https://en.wikipedia.org/wiki/Perspective_distortion) | Mesma distância dá mesma geometria; cortes de mesma cobertura são idênticos | Enciclopédia aberta; trechos sem referência na página | T alta. A alta: princípio de óptica geométrica |
| E02 | A homografia vale para um plano ou para câmera que só gira; com deslocamento, depende do plano | OpenCV 4.x, tutorial de homografia. [Link](https://docs.opencv.org/4.x/d9/dab/tutorial_homography.html); Wikipedia, "Homography (computer vision)". [Link](https://en.wikipedia.org/wiki/Homography_(computer_vision)) | Três casos; fórmula H = R − t·nᵀ/d | Livro de referência não aberto | T alta. A alta |
| E03 | Endireitar deforma a imagem existente; custa borda, nitidez e proporção | darktable, "rotate and perspective". [Link](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/rotate-perspective/); Wikipedia, "Perspective control". [Link](https://en.wikipedia.org/wiki/Perspective_control); DxO, guia. [Link](https://userguides.dxo.com/viewpoint/en/volume-deformation-correction/) | "Warping the image"; objetos achatados; "significant cropping" | Um trecho marcado "citation needed"; Adobe não lida; perda de nitidez não medida | T média-alta. A alta |
| E04 | Outra vista exige preencher o que estava encoberto | Stern, Sobol & Litany, "Appreciate the View", arXiv:2511.12675, 16/11/2025. [Link](https://arxiv.org/html/2511.12675) | Acerto = visível preservado e encoberto "plausibly inpainted" | Fala de avaliação, não de imóveis | T alta. A alta |
| E05 | Editores gerais erram a posição de câmera pedida | Xiao et al., "SpatialEdit", arXiv:2604.04911v2, 08/04/2026, seção 1, Tabelas 2 e 4. [Link](https://arxiv.org/html/2604.04911) | Erro de vista de 0,80 a 0,92 em quatro editores; 0,243 no modelo dos autores | Autores vendem o próprio modelo; sem réplica; gerador em uso fora da tabela | T média. A média |
| E06 | Edição por IA falha em sombra, reflexo e brilho; brilhos dependem do ponto de vista | Pu et al., "PICABench", arXiv:2510.17681v2, 21/10/2025, seção 4.2 e apêndice A.1.1. [Link](https://arxiv.org/html/2510.17681v2) | Modelos abertos abaixo de 60 pontos; dois fechados pouco acima | Avalia edições gerais; modelos de 2025 | T alta. A média, por analogia |
| E07 | Síntese de vista piora com entrada única em cena de imóvel e com vista distante | Zhou et al., arXiv:2503.14489v2, 01/04/2025, seção 4 e apêndice A. [Link](https://arxiv.org/html/2503.14489v2) | Limitações escritas pelos autores | Um modelo | T alta. A média |
| E08 | Complemento de "múltiplos ângulos" sem limitações declaradas nem teste independente | fal, ficha no Hugging Face. [Link](https://huggingface.co/fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA) | 96 poses; treino em cenas sintéticas | Lido por resumo automático | T média |
| E09 | O fabricante do gerador admite falhas de consistência e de composição | OpenAI, guia "Image generation", "Limitations", lido em 26/12/2026. [Link](https://platform.openai.com/docs/guides/image-generation) | Texto das limitações | Não fala de câmera; não mede nada | T alta. A média |
| E10 | Lente muito aberta estica objetos na borda; corrigir troca um defeito por outro | Wikipedia, "Rectilinear lens". [Link](https://en.wikipedia.org/wiki/Rectilinear_lens); Shih, Lai & Liang, SIGGRAPH 2019. [Link](https://people.csail.mit.edu/yichangshih/wide_angle_portrait/) | Descrição do efeito; correção local testada de 70° a 120° | Artigo trata de rostos; só resumo | T média. A média |
| E11 | Celular: principal 26 mm; ultra-angular 13 mm, 120° | Apple, iPhone 16 Tech Specs. [Link](https://www.apple.com/iphone-16/specs/) | Especificação | Um modelo | T alta |
| E12 | Campo, esticamento na borda e custo do corte | Cálculo. Campo horizontal = 2·atan(18/f), quadro de 36 mm. Esticamento = 1/cos(meio campo). Fração de pontos = (f₁/f₂)² | 13 mm: 108°, 1,70. 16 mm: 97°, 1,51. 24 mm: 74°, 1,25. 26 mm: 69°, 1,22. 35 mm: 54°, 1,12. 50 mm: 40°. Corte 26→35: 55%; 26→50: 27%; 13→24: 29% | Lente ideal; celular corrige parte; não medido | T alta (refeito por mim). A média |
| E13 | Airbnb remove conteúdo em que IA esconde defeito ou acrescenta atributo | Airbnb, artigo 2895, "Listing accuracy". [Link](https://www.airbnb.com/help/article/2895); artigo 546. [Link](https://www.airbnb.com/help/article/546) | Citação literal, lida em 25/12/2026 | Sem data de vigência; não cita corte nem extensão de quadro | T alta. A alta |
| E14 | iFood: IA permitida com aviso de imagem ilustrativa; foto real recomendada; edição básica aceita | iFood, guia de 20/05/2026, seção sobre foto real e IA. [Link](https://blog-parceiros.ifood.com.br/como-tirar-foto-de-comida-para-delivery/) | Citação literal | É blog; Termos não lidos. Ver também CL-E53 | T média-alta. A alta |
| E15 | iFood: imagem melhorada ou gerada só se coerente com o produto entregue | Reportagem de 25/06/2025. [Link](https://www.tnh1.com.br/noticia/nid/imagens-de-refeicoes-feitas-com-ia-no-ifood-irritam-consumidores/) | Nota da empresa reproduzida | Fonte secundária | T média |
| E16 | CDC: oferta vincula; publicidade enganosa, inclusive por omissão; ônus da prova de quem patrocina | Lei 8.078/1990, arts. 30, 35 a 38, 66 a 69. [Link](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | Texto legal | Aplicação a foto editada é interpretação; sem jurisprudência achada | T alta. A média |
| E17 | Lei da Califórnia: ângulo, endireitar e cortar são ajuste comum; acrescentar ou mudar elementos é alteração | Seção 10140.8, reprodução. [Link](https://www.open-homes.com/blog/what-you-need-to-know-about-ab-723-digitally-altered-photo-disclosure/); análise legislativa. [Link](https://sjud.senate.ca.gov/media/1938) | Definição e exclusões | Lei estrangeira, venda de imóveis; texto oficial não lido | T média. A baixa |
| E18 | Outras plataformas de comida exigem item real e porção realista; uma proíbe IA | Deliveroo. [Link](https://help.deliveroo.com/en/articles/3295699-sending-in-your-own-images-as-a-restaurant); DoorDash. [Link](https://help.doordash.com/en-us/merchants/article/common-photo-issues-explained) | Citações literais | Não operam as regras do iFood | T alta. A baixa |
| E19 | Lente aberta em cômodo pequeno só com aviso; não se a representação for injusta | Propertymark / Warwickshire Trading Standards, Assured Advice 19, 2016, revisto em 2020. [Link](https://www.propertymark.co.uk/resource/property-photography.html) | Orientação oficial britânica | Não vale no Brasil | T alta. A baixa |
| E20 | Câmera nivelada, sem inclinar | Airbnb, guia de 2024. [Link](https://www.airbnb.com/resources/hosting-homes/a/how-to-take-great-photos-for-your-listing-687); Airbnb Homes photo brief, "Composition". [Link](https://www.airbnb.ca/e/homes-photo-brief) | Regra da plataforma | Diretriz, sem teste | T alta. A alta como convenção |
| E21 | Altura de 1,2 a 1,5 m; móveis no terço central | Airbnb brief, "Camera height"; PFRE. [Link](https://photographyforrealestate.net/how-high-should-your-camera-be-when-shooting-real-estate-interiors/); HDRsoft. [Link](https://www.hdrsoft.com/learn/best-height-for-shooting-real-estate-interiors.html) | Mesma faixa em várias páginas | "4ft or 1.5m" é incoerente; conta como uma convenção | T média. A média |
| E22 | Altura segue o móvel: 38 a 61 cm acima de bancada e cama | PFRE, mesma página | Regra por cômodo | Fonte única, sem autor | T média-baixa |
| E23 | Arquitetura e design: câmera mais baixa; luz natural com lâmpadas apagadas | Adobe. [Link](https://www.adobe.com/creativecloud/photography/hub/guides/architectural-photography-camera-settings.html); Houzz, 2013. [Link](https://www.houzz.com/magazine/how-to-compose-your-shot-for-stunning-home-photography-stsetivw-vs~15218773) | Dois fotógrafos declaram a prática | Preferência; o roteiro de luxo não confirma | T média. A baixa |
| E24 | Verticais convergem por inclinação; são sinal de foto ingênua | Photo Ephemeris, 15/04/2025. [Link](https://photoephemeris.com/en/articles/architectural-photography-part-1-perspective) | Geometria e juízo de ofício | Há quem defenda correção parcial | T alta no fato; média no juízo |
| E25 | Um ponto: estático, monumental, elegante. Dois pontos: volume, planta. Não parar no meio | Photo Ephemeris; PFRE, 2018. [Link](https://photographyforrealestate.net/?p=27944); Fstoppers, 2019. [Link](https://fstoppers.com/architecture/are-you-making-these-common-mistakes-your-architectural-photography-371093); Fstoppers, 2021. [Link](https://fstoppers.com/education/4-easy-ways-improve-your-real-estate-photography-compositions-563000) | Preferências coerentes | Zillow diz o contrário sobre tamanho (só trecho de busca); sem teste | T média-baixa. A baixa |
| E26 | Airbnb pede mais frontais que em ângulo | Airbnb Homes photo brief, "Coverage" | 2 a 3 frontais e 1 a 2 em ângulo por cômodo principal | Vale para fotógrafo contratado | T alta |
| E27 | Faixas de lente: 16–20, 20–24, 35–50 mm; nada abaixo de 16 mm | Airbnb Homes photo brief, "Vantage points and lenses", "Equipment" | Especificação | — | T alta |
| E28 | Arquitetura não passa de 24 mm; menos imagens; câmera longe dos móveis; "vazio demais" é defeito | Fstoppers, 2019; DPS. [Link](https://digital-photography-school.com/?p=131170); Fstoppers, 2024. [Link](https://fstoppers.com/architecture/5-tips-more-effective-interior-photographs-657714); Houzz | Preferências de autores | Cômodo pequeno pede mais aberto | T média |
| E29 | Janela clara a mais de 45° do centro; sombras dão profundidade | DPS, c. 2016. [Link](https://digital-photography-school.com/shoot-real-estate-photography-using-natural-light/) | Regra de uma autora | Fonte única; conflita com a frontal de janela ao fundo | T baixa-média |
| E30 | Luz natural, sem flash, várias exposições com janela; cada cômodo na sua melhor hora | Airbnb Homes photo brief, "Art Direction" | Diretriz | Ao anfitrião: acender a luz se estiver escuro | T alta |
| E31 | O roteiro de luxo do Airbnb não muda altura nem lente | Airbnb Luxe photo brief. [Link](https://www.airbnb.co.uk/e/luxe-homes-photo-brief) | Mesmos valores; mais frontais, verticais e vinhetas | Contraria "luxo = mais baixo e mais fechado" | T alta |
| E32 | Enquadramento: três distâncias; assunto centrado; vinheta "para transmitir intimidade"; espaço para o corte quadrado; passar do batente; faixa de piso no primeiro plano | Airbnb, guia de 2024; Luxe brief; Airbnb, página de composição. [Link](https://www.airbnb.ca/e/prc-homes-composition); Fstoppers, 2021; Houzz | Convenções e preferências | Sem teste; números de cobertura só do Airbnb | T média |
| E33 | O ângulo de baixo melhora a avaliação do produto só em certas condições de atenção | Meyers-Levy & Peracchio, *Journal of Marketing Research* 29(4), 1992, resumo. [DOI](https://doi.org/10.1177/002224379202900406) | 2 experimentos, EUA; desfecho: avaliação do produto | Só resumo; sem réplica direta; citado por engano em outra revista | T alta. A baixa |
| E34 | Propriedades de estilo só comunicam com processamento amplo | Peracchio & Meyers-Levy, *Journal of Consumer Research* 32(1), 2005, resumo. [DOI](https://doi.org/10.1086/429599) | 2 experimentos | Tensão aparente com E33 | T alta. A baixa |
| E35 | O mesmo ângulo ajuda um perfil e prejudica outro | Yang, Zhang & Peracchio, *Journal of Consumer Psychology* 20(4), 2010, resumo. [DOI](https://doi.org/10.1016/j.jcps.2010.06.012) | 3 experimentos | Só resumo | T alta. A baixa |
| E36 | Pistas de verticalidade elevam luxo percebido do produto; preço e compra dependem do produto | van Rompay et al., *Psychology & Marketing* 29(12), 2012, resumo. [DOI](https://doi.org/10.1002/mar.20574) | 3 experimentos, Holanda | Só resumo; um laboratório; produtos | T alta. A baixa |
| E37 | Ângulo não mudou intenção de compra de joias | Engbers, tese de bacharelado, U. Twente. [PDF](https://essay.utwente.nl/fileshare/file/60945/BSc_C_Engbers.pdf) | 98 estudantes mulheres, 3 ângulos de 18°; nulo | Graduação; ângulo menor que o do clássico | T alta. A baixa-média |
| E38 | Ângulo não mudou notas emocionais de fotos de quarto de hotel | Abu Seman, Abdul Hamid & Muhid, *J. Creative Industry and Sustainable Culture* 4, 2025, resumo. [Link](https://e-journal.uum.edu.my/index.php/jcisc/article/view/28705) | 455 viajantes, Malásia, 6 fotos; nulo | Revista pequena; só resumo; impressão declarada. Outro estudo de hotéis cita "ângulo de tomada" entre fatores que vendem, sem dizer qual. [Link](https://ideas.repec.org/a/pal/palcom/v10y2023i1d10.1057_s41599-023-01529-w.html) | T média-alta. A média |
| E39 | Confiança maior com câmera na altura dos olhos | Baranowski & Hecht, *Empirical Studies of the Arts*, 2018. [PDF](https://experimental.psychologie.uni-mainz.de/files/2024/06/2018BaranowskiHecht_Camera_Angle.pdf) | 34 estudantes, Alemanha; 12 atores em vídeo; 5,03 contra 4,27 e 4,57 | Pessoas, não espaços; amostra pequena | T alta. A baixa |
| E40 | "Mais alto = mais poder" não se repetiu para a magnitude da elevação | Giessner & Schubert, *Collabra: Psychology* 5(1):25, 2019. [PDF](https://repositorio.iscte-iul.pt/bitstream/10071/20005/1/giessner%20schubert%20Collabra%202019.pdf) | Réplica registrada com antecedência | Organogramas, não câmera | T alta. A baixa |
| E41 | Não há meta-análise do ângulo vertical da câmera | Buscas dos pesquisadores | Nenhum resultado | Ausência não prova inexistência | Média |
| E42 | Foto de lente curta parece expandida em profundidade porque é vista de longe demais | Cooper, Piazza & Banks, *Journal of Vision* 12(5):8, 2012, resumo. [DOI](https://doi.org/10.1167/12.5.8) | Experimentos de percepção, EUA | Só resumo; não testa anúncio | T alta. A média |
| E43 | Altura visual dos olhos mais baixa faz salas parecerem maiores | von Castell, Oberfeld & Hecht, *JEP: HPP* 47(8), 2021. [PDF](https://experimental.psychologie.uni-mainz.de/files/2024/05/2021von-castell-eye-height.pdf) | 31 observadores em realidade virtual; efeitos médios; 144 observadores com salas reais e virtuais | Altura extrema; não é foto | T alta. A média-baixa |
| E44 | Não há experimento revisado por pares sobre grande-angular em anúncio e decepção | Buscas dos pesquisadores | Só pesquisa de portal, relatos e regras de divulgação | Fontes fracas | Média |
| E45 | A regra dos terços tem papel pequeno, se algum | Amirshahi et al., *Art & Perception* 2, 2014. [PDF](https://uniklinikum-jena.de/anatomie1_media/Inhalte/AmirshahiARTP2014-font-1.pdf) | 20 avaliadores, 200 fotos; 0,59 contra 0,54 | Poucos avaliadores; fotos gerais | T alta. A média |
| E46 | Preferência pelo objeto no centro e voltado para dentro | Palmer, Gardner & Wickens, *Spatial Vision* 21, 2008, resumo. [DOI](https://doi.org/10.1163/156856808784532662); resumos de pôster. [Link](https://palmerlab.berkeley.edu/spatial.html) | Escolha forçada, EUA | Objeto isolado; o contexto pode inverter | T alta. A média |
| E47 | Vista preferida difere entre objeto e cena | Higgins, tese de doutorado, U. Illinois, 2011. [PDF](https://www.ideals.illinois.edu/items/25016/bitstreams/86303/data.pdf) | 6 experimentos | Estímulos em parte de arame | T alta. A baixa |
| E48 | Detalhe denso prejudica; arranjo elaborado ajuda | Pieters, Wedel & Batra, *Journal of Marketing* 74(5), 2010, resumo. [DOI](https://doi.org/10.1509/jmkg.74.5.048) | 249 anúncios, rastreamento do olhar | Anúncios impressos | T alta. A média |
| E49 | Mais espaço entre produtos: produto mais bonito, loja mais prestigiosa | Sevilla & Townsend, *Journal of Marketing Research* 53(5), 2016, resumo. [DOI](https://doi.org/10.1509/jmr.13.0601) | Laboratório e campo, EUA | Exposição de produtos | T alta. A baixa-média |
| E50 | Preferência por linhas horizontais e verticais e por formas paralelas à moldura | Latto, Brain & Kelly, *Perception* 29, 2000. [PDF](https://homepage.villanova.edu/diego.fernandezduque/Teaching/CognitivePsychology/Lectures_and_Labs/s2objectRecognition/sReading/AestheticsModrianLatto.pdf); Joye & Fennis, *Psychology & Marketing* 41(4), resumo. [DOI](https://doi.org/10.1002/mar.21959) | 8 pinturas em 8 orientações; capas de disco (associação e 2 experimentos) | Arte abstrata e capas; não mede calma | T alta. A baixa-média |
| E51 | Não há experimento sobre horizonte torto e desconforto | Busca dos pesquisadores | Só guias e enciclopédia | Convenção | Média |
| E52 | "Dominância diagonal" = proximidade da região saliente às diagonais do quadro | Zhang et al., versão preliminar, seção 2.2.1 e Tabela 6. [PDF](https://higherbookings.com/wp-content/uploads/2018/09/How-Much-is-an-Image-Worth-Airbnb-Property-Demand-Analytics-Leveraging-A-Scalable-Image-Classification-Algorithm.pdf) | Definição textual | Fórmula no apêndice, não lida | T alta para esta versão |
| E53 | "Equilíbrio visual" = simetria em torno da linha central vertical | Mesma fonte, Tabela 6 | Definição textual | Idem | T alta para esta versão |
| E54 | Composição associada a dias reservados: diagonal 1,245; terços 0,891; equilíbrio de cor 0,729; de intensidade 0,561. Figura-fundo: 2,624; 2,201; 0,272 | Mesma fonte, Tabela 8 | 7.711 imóveis, 7 cidades dos EUA, 2016–2017; pontos percentuais de dias reservados por desvio-padrão do atributo médio do anúncio; associação | Versão preliminar; outro manuscrito traz outros números (CL-E55); artigo publicado não lido; câmera não medida | T alta para esta versão. A baixa |
| E55 | Regra dos terços não difere entre boas fotos de anfitrião e de fotógrafo | Mesma fonte, Tabela 7 | −0,089 contra −0,089 | Versão preliminar | T alta. A baixa |
| E56 | Na capa, o conteúdo pesa mais que a técnica; quarto na capa associado a menos reservas | He, Li & Wang, *International Journal of Research in Marketing* 40(4), 2023, resumos. [RePEc](https://ideas.repec.org/a/eee/ijrema/v40y2023i4p760-780.html); [Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.ijresmar.2023.04.001?fields=title,abstract) | Nova York e São Francisco, 16 noites de festas; taxa de reserva | Dois resumos com tamanhos diferentes (35% e 13%), não comparáveis; usar só a direção | T média. A baixa |
| E57 | Mais cores diferentes, menos status percebido; bordas com efeito em U | Adam & Wen, *Journal of the Academy of Marketing Science* 54(5), 2026, resumo. [DOI](https://doi.org/10.1007/s11747-026-01178-w) | Mais de 400.000 imagens de marcas e um experimento | Só resumo; marcas, não interiores | T alta. A baixa-média |
| E58 | O simples é lido como mais barato de produzir | Min, Liu & Anderson, *Journal of Consumer Research* 51(6), 2025, resumo. [RePEc](https://ideas.repec.org/a/oup/jconrs/v51y2025i6p1167-1185..html) | Custo inferido e disposição a pagar | Só resumo; produtos; mais fraco quando visto sozinho | T alta. A média |
| E59 | Distância sinaliza prestígio para marca de luxo e prejudica marca popular | Chu, Chang & Lee, *Journal of Marketing*, 2021, resumo. [DOI](https://doi.org/10.1177/00222429211000706) | Vários estudos, um com cliques | Só resumo; anúncios de produto | T alta. A baixa-média |
| E60 | Espaço em branco é código cultural; pouco espaço dá confinamento; muito só ajuda com imagem dinâmica | Pracejus, Olsen & O'Guinn, *Journal of Consumer Research* 33(1), 2006, resumo. [DOI](https://doi.org/10.1086/504138); Liu & Li, *SAGE Open* 14(4), 2024, resumo. [DOI](https://doi.org/10.1177/21582440241294129) | Teoria histórica; 2 estudos | Só resumos; anúncios | T média. A baixa |
| E61 | Bens de luxo mais alto na página: mais preferência | Chan & Northey, *Journal of Business Research* 132, 2021, resumo. [RePEc](https://ideas.repec.org/a/eee/jbrese/v132y2021icp136-145.html) | 3 experimentos | Posição na tela, não câmera | T média. A baixa |
| E62 | Não há estudo brasileiro experimental sobre ponto de vista em foto de hospedagem ou comida | Buscas dos pesquisadores | Só trabalhos de conclusão e levantamento pequeno | CAPES, SciELO e ANPAD não consultados | Média |
| E63 | Não há estudo que cruze ponto de vista e direção da luz | Buscas dos pesquisadores | Só achados separados | — | Média |
| E64 | O sistema visual presume luz vinda de cima, com desvio para a esquerda | Mamassian & Landy, 2001. [PDF](https://www.psy.gla.ac.uk/~martinl/Assets/MCMPS/MamassianLandy01.pdf); revisão. [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2941312) | Achado clássico de percepção | Só trecho de busca; originais não lidos | T média. A baixa: não testado com pratos |
| E65 | A percepção da iluminação em fotos depende de brilhos e sombras | te Pas et al., *Journal of Vision* 17(8):2, 2017, resumo. [DOI](https://doi.org/10.1167/17.8.2) | Fotos de três objetos | Só resumo | T média |
| E66 | Teto e paredes mais claros aumentam a altura percebida | Oberfeld & Hecht, *Human Factors* 53(3), 2011. [PDF](https://www.staff.uni-mainz.de/oberfeld/downloads/oberfeld_hecht_2011.pdf) | Salas virtuais; crença de especialistas sobre contraste não se confirmou | Não é foto | T média-alta. A baixa |
| E67 | Janelas maiores aumentam a amplitude percebida | Tural & Tural, *Frontiers in Psychology* 15, 2024, resumo. [DOI](https://doi.org/10.3389/fpsyg.2024.1473520) | 35 universitários, 16 interiores em tela e realidade virtual | Não variou ângulo nem lente | T média. A baixa |
| E68 | Estética profissional eleva atratividade e intenção de reserva | Marder et al., *Journal of Travel Research*, 2019, resumo. [PDF](https://www.pure.ed.ac.uk/ws/files/120559224/MarderEtalJTR2019TheRoleOfPhotographAesthetics.pdf) | 4 experimentos on-line, 1.282 pessoas | Não isola lente nem ângulo; intenção, não reserva | T média. A média |
| E69 | Assimetria ligada a marca empolgante; diagonais comunicam atividade | Bajaj & Bond, *Journal of Consumer Psychology* 28(1), 2018, resumo. [DOI](https://doi.org/10.1002/jcpy.1009); Schlosser et al., *Journal of Consumer Psychology* 26(4), 2016, resumo. [DOI](https://doi.org/10.1016/j.jcps.2016.01.003) | Elementos de marca; logotipos e textos | Não são linhas de fuga numa foto | T média. A baixa |
| E70 | Foto de cima reduz a escolha de comida não saudável em relação à vista do comensal | Meersseman, Vermeir & Geuens, *Food Quality and Preference* 89, 2021, resumo. [DOI](https://doi.org/10.1016/j.foodqual.2020.104140) | Experimentos, Bélgica (pela afiliação); escolha | Só resumo; só comida não saudável | T alta. A média |
| E71 | Três quartos ganha em sabor percebido e vontade de comer; de cima passa marca moderna | Jacobs, monografia de graduação, U. San Diego, 2017, resumo. [Link](https://digital.sandiego.edu/honors_theses/42) | 4 experimentos | Sem revisão por pares; amostras desconhecidas | T alta. A baixa |
| E72 | A área visível serve de atalho para a porção; empilhado parece menor | Szocs & Lefebvre, *Journal of Business Research* 75, 2017, resumo. [RePEc](https://ideas.repec.org/a/eee/jbrese/v75y2017icp249-257.html) | Porção percebida e consumo | Prato real, não foto | T alta. A média-baixa |
| E73 | Orientação do prato na foto muda preferência e disposição a pagar | Michel et al., *Food Quality and Preference* 44, 2015, resumo. [DOI](https://doi.org/10.1016/j.foodqual.2015.04.015) | 3 experimentos on-line | Um prato só; rotação, não altura | T média. A baixa |
| E74 | Ângulos por tipo de prato, segundo o iFood | iFood, guia de 20/05/2026, "Os 3 ângulos". [Link](https://blog-parceiros.ifood.com.br/como-tirar-foto-de-comida-para-delivery/); iFood, fotos de hambúrguer. [Link](https://blog-parceiros.ifood.com.br/fotos-hamburguer/) | Citação literal | Convenção, sem dado | T alta. A alta como orientação |
| E75 | Mesma divisão em outras plataformas e numa escola de culinária | DoorDash. [Link](https://merchants.doordash.com/en-us/blog/restaurant-menu-photography); Uber Eats. [Link](https://merchants.ubereats.com/nl/en/restaurant-submitted-photos); Deliveroo; ICE. [Link](https://www.ice.edu/blog/food-photography-angles-and-composition) | Quatro fontes concordam | Uma lida por resumo automático | T alta como convenção |
| E76 | iFood: 4:3, JPG ou PNG, até 10 MB, uma foto por produto; fundo neutro; sem zoom digital | iFood, guia de 20/05/2026; iFood, "15 dicas", 11/07/2025. [Link](https://blog-parceiros.ifood.com.br/foto-de-comida/) | Citação literal | "300 x 275" não é 4:3; não conferido no Portal | T média |
| E77 | Item inteiro, centrado, 50% a 70% do quadro, fundo simples, sem esticar | DoorDash, central de ajuda | Requisitos literais | Regra de outra plataforma | T alta. A média |
| E78 | Luz lateral dá textura; contraluz dá brilho; ângulo baixo com contraluz estoura | iFood, guia; Canon. [Link](https://snapshot.asia.canon/en/article/whats-a-simple-way-to-capture-the-texture-of-food); ExpertPhotography. [Link](https://expertphotography.com/food-photography-lighting/) | Três guias concordam | Ofício, sem medição | T média-alta como convenção |
| E79 | Percentuais de venda de plataformas são autodeclarados | DoorDash, blog; iFood, "15 dicas" | "87% dos consumidores…"; "no mínimo 15%…" | Sem método público. **Não usar** | T alta de que não são conferíveis |

### 5.6 Correspondência entre os códigos dos pesquisadores e os deste relatório

| Notas de origem | Códigos antigos → novos |
|---|---|
| Evidência científica (P) | P01→E33; P02→E34; P03→E35; P04→E36; P05→E37; P06→E38; P07→E39; P08→E40; P09→E41; P10→E42; P11→E43; P12→E44; P13→E45; P14→E46; P15→E47; P16→E48; P17→E49; P18→E50; P19→E51; P20→E52; P21→E53; P22→E54; P23→E55; P24→E56; P25→E70; P26→E71; P27→E72; P28→E63; P29→E57; P30→E58; P31→E59; P32→E62 |
| Ofício de interiores (E das notas) | E01→E20; E02→E21; E03→E22; E04→E23; E05→E24; E06→E25; E07→E26; E08→E27; E09→E28; E10→E01; E11→E11; E12→E12; E13→E19; E14→E29; E15→E30; E16→E31 |
| Reenquadrar e comida (E das notas) | E01→E01; E02→E02; E03→E03; E04→E04; E05→E05; E06→E06; E07→E07; E08→E08; E09→E09; E10→E13; E11→E13; E12→E14; E13→E15; E14→E16; E15→E17; E16→E18; E17→E74; E18→E75; E19→E76; E20→E77; E21→E78; E22→E71; E23→E10 |
| Sem código nas notas, codificados aqui | E32, E60, E61, E64, E65, E66, E67, E68, E69, E73, E79 |

---

## 6. Nota ao revisor

**Versão 1.0, de 26/12/2026.** Primeira versão. Não substitui nenhum arquivo.

**Materiais examinados.** As três notas de pesquisa, inteiras. A versão 2.0 do estudo de cor e luz, inteira. O roteiro "Pesquisador Profissional". Do parecer corrigido: abertura, lista de achados e registro de correções de 25/12/2026; o corpo dos achados não foi relido. No repositório: as decisões do dono de 23 a 25/12/2026 sobre ângulo, perspectiva e distorção; a linha de câmera do pedido do Padrão 02; o cabeçalho da ferramenta de endireitar. Nenhuma imagem de cliente foi examinada. Nenhum outro arquivo foi alterado.

**Partes não verificadas.**
- **Nenhuma fonte externa foi reaberta por mim.** Tudo depende da leitura dos pesquisadores. As frases de páginas de ofício vieram de uma ferramenta que devolve trechos; conferir na página antes de citar em público.
- As tabelas do artigo publicado do estudo do Airbnb. Todos os coeficientes vêm da versão preliminar.
- Os textos completos da maior parte dos estudos de psicologia e marketing (lidos em resumo). Amostras e tamanhos de efeito de E33, E36, E57, E59 e E70 são desconhecidos.
- Qual dos dois resumos de E56 corresponde ao artigo final.
- O desempenho do gerador em uso em qualquer mudança de câmera. Não há avaliação publicada.
- Os Termos do iFood para parceiros e a especificação de tamanho da foto.
- Nenhum teste foi feito: nem de nitidez perdida ao endireitar, nem com pessoas, nem com clientes.
- A afirmação de óptica sobre sombras e brilhos (seção 3.1) está nas notas sem fonte aberta.
- A inferência sobre câmera baixa e reflexo em superfícies horizontais (tabela 4.1) é minha, por geometria; nenhuma fonte a testa.

**Limitações.** Quase tudo sobre posição de câmera em interiores é convenção de ofício. A evidência medida vem de produtos, rostos, pinturas, capas de disco, realidade virtual e vitrines; a transposição para foto de cômodo em tela de celular é inferência em todos os casos. Não há dado brasileiro. As conclusões sobre IA envelhecem rápido. As regras de plataforma têm data de leitura, não de vigência. As ausências dependem do alcance de buscas feitas sem bases pagas.

**Tensões entre a evidência e as regras da empresa (nenhuma regra é declarada alterada).**
1. **"Perspectivas diferentes" e "objetos originais preservados".** Só o reenquadramento atende às duas ao mesmo tempo. Ponto de vista novo por IA contraria "objetos preservados", "fiel ao lugar" e "a IA não refaz a imagem inteira". O pedido em uso no Padrão 02 já manda manter ponto de vista e enquadramento, o que está de acordo com a evidência.
2. **Correção de inclinação.** A regra mais consensual do ofício é ter verticais retas. O caminho que conserva os objetos é o cálculo sobre a própria foto, recusado em 24/12/2026. Os registros que li não dizem o motivo da recusa. Hoje a inclinação é corrigida pelo gerador, que refaz a imagem. Não proponho mudar; o teste T2 só mediria as duas opções, se o dono mandar.
3. **"Luxo e minimalismo por ângulo, luz e sombra".** A parte "ângulo" tem evidência fina e nula nos casos próximos. A parte "minimalismo" tem evidência a favor e contra. A parte "sombra" segue como no estudo de cor e luz.
4. **Minimalismo e objetos preservados.** Reduzir detalhe solto tem apoio (E48), mas a câmera só oferece o corte, e o corte não pode esconder dado essencial.
5. **Decoração solta e cor.** O achado de "menos cores" (E57) favorece peças neutras, o que coincide com as composições já aprovadas.
6. **Sem texto na imagem.** Coincide com as regras das plataformas de comida. O aviso de imagem ilustrativa do iFood vai na descrição do item.

**Decisões pendentes do dono.**
1. Aceitar ou não a resposta sobre "perspectivas diferentes": variações de enquadramento de uma foto, e pontos de vista novos só com mais fotos reais.
2. Autorizar ou não o envio do guia de captação a anfitriões e restaurantes (seção 4.5), e com que texto.
3. Autorizar ou não o teste T2, que toca a correção recusada em 24/12/2026.
4. Autorizar ou não o teste T3, que mede o gerador numa mudança de vista, só como medição.
5. Decidir se cortes (plano médio e detalhe) entram na entrega como "perspectivas" adicionais.
6. Decidir se capa e ordem das fotos viram serviço (já pendente no estudo de cor e luz).
7. Decidir se, em comida, a empresa passa a pedir a foto a 45° para pratos que não são planos.
8. Decidir se vale obter o artigo publicado do estudo do Airbnb e os textos completos de E36, E38, E42, E57 e E70.
9. Levar ou não a conferência da seção 4.7 para o padrão em uso.

**Conclusões que mais merecem contestação, e o que mudaria se estivessem erradas.**

| Conclusão | Por que pode estar errada | O que mudaria |
|---|---|---|
| De uma foto só, ponto de vista novo sempre altera objetos | A geometria é segura. O desempenho da IA foi medido em poucos testes, nenhum com o gerador em uso, e os modelos mudam depressa | Se um teste próprio mostrar objetos fixos intactos em deslocamentos pequenos, abriria uma faixa estreita de uso. A parte encoberta continuaria inventada |
| "Câmera baixa = luxo" não está comprovado para cômodos | Os nulos são um trabalho de graduação e um artigo de revista pequena lido em resumo; o estudo a favor também foi lido só em resumo | Se o efeito existir em cômodos, o guia de captação deveria pedir câmera mais baixa, e a parte "ângulo" da direção ganharia apoio |
| Câmera mais baixa faz o cômodo parecer maior | Vem de realidade virtual, com altura extrema | Se não valer em foto de celular, a linha "baixa" das tabelas vira só preferência |
| A composição do estudo do Airbnb não mede posição de câmera | Li só as definições da versão preliminar; o artigo publicado pode definir de outro modo | A ressalva da seção 3.5 ao estudo de cor e luz teria de ser revista |
| Para comida, 45° é melhor padrão que a vista de cima | Um artigo em resumo, só com comida não saudável, e uma monografia | Se a vista de cima não for menos vívida para os pratos dos clientes, a convenção por tipo de prato basta |
| Minimalismo pode parecer "barato" em imóvel simples | O estudo trata de produtos comparados lado a lado; anúncios são vistos um a um | Se não valer para cômodos, a direção minimalista teria menos risco do que este estudo indica |
| A posição em relação à janela decide a luz da foto | É síntese de convenções; nenhuma fonte compara as três posições em interiores | O guia de captação poderia estar pedindo a posição errada para certos cômodos; T5 mostraria |
| O guia de captação melhora o material recebido | É proposta; depende de o cliente seguir | Sem adesão, o serviço fica limitado a reenquadrar o que chega |
