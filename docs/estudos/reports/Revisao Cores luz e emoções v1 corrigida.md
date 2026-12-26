# Cores, luz e emoções · Parecer de revisão

**Relatório analisado** — *A cor comunica; claridade e luz decidem*, versão 1.0, de 24/12/2026.  
**Parecer independente** — 24/12/2026 · Fotografia, design, percepção visual e avaliação de evidências.  
**Versão corrigida** — 25/12/2026 · Incorpora as correções da revisão deste parecer. O arquivo de 24/12/2026 foi preservado. O registro do que mudou está na seção 7. Esta versão passou por checagens por programa, mas não por leitura independente.

## Decisão de uso

**Use a versão 1.0 para planejar ensaios internos. Antes de adotá-la como manual de edição ou argumento comercial, corrija a interpretação do estudo do Airbnb, a orientação de publicação no iFood e os números apresentados como expectativa de resultado.**

O erro com maior impacto na edição é traduzir *image clarity* como nitidez. O estudo conta pixels acima de um nível de brilho. Uma foto fora de foco pode obter valor alto nessa medida. Portanto, o coeficiente citado não justifica reforçar nitidez nem define a ordem dos ajustes.

| Prioridade | Decisão para a empresa | Onde agir |
|---|---|---|
| Antes de editar | Avaliar foco por inspeção da foto. Retirar a sequência de ajustes atribuída aos coeficientes de ocupação. | A01 e A03 |
| Antes de publicar | Conferir se o que aparece será entregue. No iFood, verificar a sinalização obrigatória quando houver IA ou retoque que peça aviso pela regra descrita em A02. | A02 e A12 |
| Antes de citar números | Isolar resultados de cada versão, país, unidade e desfecho. Remover percentuais do discurso de venda. | A03 a A06 |
| Antes de fixar um estilo | Comparar sombra e paleta em fotos fiéis. Medir separadamente percepção, preferência e comportamento. | A07 a A10 e protocolo de teste |
| Antes de fechar a próxima versão | Corrigir exemplos e etiquetas, vincular cada conclusão ao trecho que a sustenta e registrar o que falta. | A11 a A16 e conferência E01–E52 |

**O que preservar.** A pergunta sobre o que a imagem comunica, a distinção entre associação e emoção vivida, a fidelidade ao imóvel e ao prato, a cautela com promessas de venda, a separação entre identidade e produto e os exemplos de exceção. Mantêm-se as restrições registradas na seção 2 para imagens de clientes, inclusive sem texto sobreposto, flores ou alteração de características fixas.

**Cobertura.** Examinei as 453 linhas do arquivo *Cores luz e emoções.md*, as seis seções, os 52 registros de evidência, as dez recomendações e as sete conclusões destacadas para contestação. As linhas abaixo seguem o Markdown original, contando linhas em branco. Adotei o objetivo da seção 2 de orientar uma pequena empresa brasileira que trabalha com imóveis, alimentação e marcas.

**Limites do trabalho.** As quatro notas de origem mencionadas no documento não vieram com o anexo. Também não as localizei pela descrição disponível. Examinei o relatório e reabri fontes por assunto. Há leituras dirigidas, resumos e pendências discriminados no registro final. Não recebi fotos nem dados comerciais de clientes. Recalculei os exemplos identificados como conferidos. Os protocolos de campo são propostas. O original foi preservado.

---

## 1. Correções prioritárias

Os códigos **A** identificam os achados desta revisão. Os códigos **E** e **R** remetem ao arquivo original. A gravidade expressa a consequência para o uso pretendido. A confiança expressa a força da verificação descrita.

**Crítico**: se aplicado, leva a decisão errada no ponto central do estudo. **Grave**: ensina algo errado ou omite condição que tende a causar falha repetida. **Moderado**: gera dúvida ou retrabalho localizado.

Confiança **alta**: o ponto foi conferido no texto, na tabela ou no documento que o sustenta, ou refeito por conta. **Média**: o ponto foi conferido só em resumo ou em parte do material, ou depende de cópia hospedada por terceiros ou de interpretação. **Baixa**: o ponto foi visto só em registro, em resultado de busca ou em fonte que relata o trabalho de outra.

### A01 · O estudo do Airbnb não mediu nitidez de foco

**Crítico · Erro de interpretação · Confiança alta na definição da medida; o coeficiente 3,440 foi conferido só na versão preliminar**  
Linhas 23, 119, 141, 259, 261, 271, 285, 390 e 447 · E33 · R1, R2 e R6. O trecho central é “nitidez +3,44”.

O [apêndice dos autores, atributos 7 a 9](https://www.contrib.andrew.cmu.edu/~psidhu/Airbnb_Image_Appendix_final.pdf#page=13) permite reconstruir o que foi calculado. A [versão preliminar, atributo 9 e tabela de coeficientes](https://higherbookings.com/wp-content/uploads/2018/09/How-Much-is-an-Image-Worth-Airbnb-Property-Demand-Analytics-Leveraging-A-Scalable-Image-Classification-Algorithm.pdf) (cópia hospedada por terceiros) já descrevia intensidade de cor. O coeficiente 3,440 confere com aquela versão. A interpretação como nitidez óptica altera o sentido do resultado. Na versão preliminar, os autores descrevem o atributo como cor clara e intensa, sem aspecto apagado, e dizem que fotos apagadas fazem regiões da imagem parecerem mal focadas; isso pode explicar a leitura como nitidez. Na conferência de 25/12/2026, o endereço do apêndice não abriu. Guarde uma cópia do PDF com a data da consulta e registre qual brilho a fórmula usa: o valor do sistema HSV, que descreve cada cor por matiz, saturação e valor, ou a escala de cinza.

| Variável do artigo | Medida operacional | Limite da medida |
|---|---|---|
| *Brightness* | Média das intensidades dos pixels | Não identifica sozinha a exposição correta. |
| *Contrast of brightness* | Desvio-padrão das intensidades na imagem inteira | Não localiza sombras, janelas estouradas ou manchas de luz. Uma cena com móveis escuros e paredes claras pode variar muito mesmo sob luz uniforme. |
| *Image clarity* | Fração de pixels com brilho entre 0,7 e 1, na escala de 0 a 1 | Não mede foco, resolução de detalhes, tremor ou efeito do controle de nitidez. |

**Contraprova numérica executada.** Usei oito valores, os quatro primeiros iguais a 0,2 e os quatro seguintes iguais a 0,8. Depois alternei 0,2 e 0,8. A disposição mudou de uma para sete transições entre vizinhos. As duas sequências mantiveram média 0,50, desvio-padrão populacional 0,30 e *image clarity* de 50%. Uma sequência uniforme de oito valores 0,75 marcou 100% e não continha uma única transição. O exemplo testa a definição da medida, sem simular uma foto de cliente.

**Substituição proposta para R1**

> Primeiro, confira se o original tem foco e detalhe suficiente nas áreas importantes. Se faltar informação indispensável, refaça a captura quando possível. Depois corrija perspectiva e corte sem ampliar artificialmente o cômodo. Ajuste o balanço de branco e a exposição, preserve texturas nas sombras e confira janelas e superfícies claras. Compare as cores dos materiais com uma referência confiável. Avalie a nitidez de saída no tamanho final. Esta é uma sequência de trabalho proposta pela empresa. O estudo de ocupação não testou essa sequência.

**Validação.** Buscar “nitidez” no resumo, nas recomendações e na nota final. Cada ocorrência precisa indicar um controle fotográfico independente ou uma fonte que realmente mediu nitidez. Não usar o limiar 0,7 como meta de edição. A [documentação do Lightroom Classic](https://helpx.adobe.com/lightroom-classic/desktop/export-photos/export-files-disk-or-cd.html) separa dimensionamento e nitidez de saída.

### A02 · A orientação do iFood exige uma etapa de transparência

**Grave · Omissão de política da plataforma · Confiança alta quanto à orientação pública**  
Linhas 29, 161, 269, 273–275, 402, 429, 438 e 441 · E45 · R5, R7 e R8.

A seção 6 informa que a página oficial de regras não havia sido localizada. O [comunicado do iFood de 29/01/2026](https://institucional.ifood.com.br/clientes/foto-com-ia-ifood/), nas seções sobre permissão, sinalização e consequências, exige representação fiel e indicação clara do caráter ilustrativo para imagens geradas ou aprimoradas por IA. O texto também aborda retoques e modificações, direitos autorais e as medidas previstas: moderação do conteúdo, advertência, suspensão do estabelecimento e, na reincidência, desativação da conta. A nota de imprensa de 2025 é insuficiente como orientação atual.

**Substituição proposta para E45 e a conferência de R7**

> Priorize uma foto real da porção entregue. Confira ingredientes, quantidade, acompanhamentos, embalagem e direitos de uso.
>
> **Quando o iFood pede aviso.** Imagem gerada ou aprimorada por IA. O comunicado do iFood também condiciona retoques e modificações ao aviso de imagem meramente ilustrativa. Para itens que variam naturalmente, como pizzas e açaís, o guia de parceiros orienta manter a foto real e acrescentar o aviso de imagem ilustrativa.
>
> **O que escrever.** O comunicado dá dois exemplos de aviso para foto com IA: “Imagem meramente ilustrativa” e “Foto gerada por inteligência artificial, apenas para fins ilustrativos”. A segunda frase só cabe em imagem gerada por IA. Nos outros casos, use a primeira.
>
> **Onde escrever.** O guia de parceiros diz “na descrição”; aqui se entende a descrição do item no cardápio. Por regra desta empresa, a foto segue sem texto sobreposto. Confira na prévia se o aviso aparece de modo claro no cadastro que o consumidor vê.
>
> **O aviso não corrige uma oferta enganosa.** Segundo o comunicado, o restaurante responde por garantir que as imagens representem de forma fiel os produtos. Descumprir as diretrizes de foto com IA pode gerar moderação do conteúdo, advertência ou suspensão do estabelecimento e, na reincidência, desativação da conta. O iFood também pode pedir ajuste, remoção ou troca de imagem que cause dúvida sobre a veracidade.
>
> **Ajuste simples em foto real.** O guia de parceiros ensina brilho, contraste, saturação (no máximo 10% para mais ou para menos), leve aumento de nitidez e corte, e não pede aviso para isso. A correção de balanço de branco não está na lista do guia. O comunicado fala em retoques e modificações sem dizer onde fica o limite. Até o iFood responder por escrito, esta empresa adota a regra abaixo.
>
> - Ajuste que vale para a foto inteira e só a deixa igual ao prato real (luz, cor, contraste, nitidez leve, corte) segue sem aviso.
> - Retoque que apaga, acrescenta ou troca algo na imagem sem mudar o que é entregue leva o aviso. Exemplos: trocar o fundo, apagar um objeto da mesa.
> - Foto que mostra ingrediente, quantidade ou acompanhamento que não vai na entrega não é publicada, com ou sem aviso.
> - Foto de banco de imagens não é o prato do restaurante: trate como ilustrativa.
>
> Se o aviso não puder ser garantido, use uma foto real sem a intervenção em questão até esclarecer a regra.

**O que no texto acima é proposta, e não regra do iFood.** A regra de quatro itens sobre ajuste simples, com os exemplos de retoque e o tratamento do banco de imagens. O uso da primeira frase de aviso fora dos casos de IA: o comunicado dá as duas frases como exemplos para foto com IA. A leitura de “na descrição” como a descrição do item no cardápio. A alternativa mais cautelosa é pôr o aviso sempre que houver qualquer retoque; o custo é chamar de ilustrativa uma foto real. A escolha cabe à empresa (seção 5, decisão 6).

**Especificações encontradas.** O [guia de parceiros atualizado em 21/05/2026](https://blog-parceiros.ifood.com.br/como-tirar-foto-de-comida-para-delivery/) recomenda 300 × 275 px, uma foto por produto, JPG, JPEG ou PNG e até 10 MB. A proporção 4:3 é sugestão de captura. A [FAQ de cadastro, tela “Foto do item”](https://static.ifood.com.br/comunicacao/faq-multisetup.pdf#page=51) também mostra HEIC, até 20 MB e 300 × 275 como mínimo. Para conciliar as duas instruções, use JPG ou PNG com até 10 MB, preserve o original em alta resolução e confira os limites e o recorte no cadastro real. Não estique 4:3 até 300 × 275. As proporções são diferentes.

**Validação.** Verificar a prévia do item e da descrição antes da publicação. O guia de parceiros exige, para imagem de IA, que o estabelecimento informe na descrição que se trata de imagem ilustrativa. Para itens com variações naturais, como pizzas e açaís, orienta manter a foto real e acrescentar o mesmo aviso. A aceitação de qualquer posição específica do aviso para todo caso de IA não foi testada. A área autenticada do Portal do Parceiro não foi examinada.

**Imóveis.** A linha 269 usa E45, que trata de alimentos. Vincule R5 às [regras do Airbnb para anfitriões, precisão do anúncio](https://www.airbnb.com.br/help/article/2895). A regra diz que as fotos e a descrição “devem representar com precisão o espaço fornecido”. Diz também que o Airbnb pedirá a remoção do conteúdo “se IA ou outra tecnologia digital tiver sido usada para editar falhas, ocultar danos, adicionar comodidades ou atributos que não façam parte de uma acomodação ou, de outra forma, deturpar o anúncio”. Em violações repetidas ou graves, o anúncio ou o anfitrião pode ser suspenso ou removido, e o anfitrião pode perder o status de Superhost.

Regra de edição desta empresa, tirada dessa cláusula:

- não apagar nem disfarçar por edição defeito ou dano do imóvel;
- não acrescentar por edição móvel, objeto, equipamento ou vista que não esteja lá;
- não alterar por edição nada que faça o imóvel parecer diferente do que é.

Corrigir luz, cor, perspectiva e corte é permitido enquanto a foto continuar igual ao lugar. Na leitura deste parecer, a política não exige a permanência de cada livro decorativo. Objeto de decoração pode entrar na foto publicada se fizer parte da montagem que o hóspede vai encontrar, validada com o anfitrião. Se a decoração for apenas um projeto, entregue-a como simulação separada, fora do anúncio.

A regra de edição acima é proposta desta versão e depende de aprovação da empresa (seção 5, decisão 7).

**Brasil.** Os [arts. 30, 31 e 37 do Código de Defesa do Consumidor](https://www2.camara.leg.br/legin/fed/lei/1990/lei-8078-11-setembro-1990-365086-normaatualizada-pl.html) tratam da oferta, da informação correta e da publicidade enganosa. A formulação específica do aviso acima vem da plataforma. Para uma campanha ou controvérsia concreta, a interpretação jurídica depende do caso e deve ser validada por profissional habilitado. Outros artigos da mesma lei, lidos no [texto compilado do Planalto](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm), tratam de prova e de publicidade enganosa. O art. 36, parágrafo único, manda o fornecedor manter os dados que sustentam a mensagem publicitária. O art. 38 põe o ônus da prova da veracidade em quem patrocina a publicidade. Os arts. 66, 67 e 69 definem crimes: afirmação falsa ou enganosa sobre produto ou serviço, publicidade que a pessoa sabe ou deveria saber ser enganosa ou abusiva, e deixar de organizar os dados que dão base à publicidade. Se e como esses artigos alcançam quem edita a foto é pergunta para advogado (seção 5, decisão 9).

### A03 · As versões do estudo mudam a ordem das associações

**Grave · Conclusão além do método · Confiança alta no resumo publicado e média na correspondência entre as tabelas**  
Linhas 23, 27, 139–141, 259, 285, 389–390, 424 e 447 · E32 e E33.

O [resumo publicado em *Management Science*](https://doi.org/10.1287/mnsc.2021.4175) informa 7.423 imóveis, 16 meses e ocupação 8,98% maior no grupo com imagens verificadas, feitas pelos fotógrafos do Airbnb. O resumo não diz se o número é aumento relativo ou em pontos percentuais. A leitura relativa é a mais provável, pelo cálculo da versão antiga descrito no parágrafo seguinte; confirme no texto completo antes de afirmar. Se ela se confirmar, uma base fictícia de 50% passaria a 54,49%. O número não trata de cliques nem de receita.

A versão antiga do artigo usa 7.711 imóveis e traz 17,51%. Nessa versão, os autores calculam o número como aumento relativo: 3,687 pontos sobre uma base de 21,057% dos dias reservados. Uma [cópia pública do manuscrito com a estimativa de 8,98%, tabelas 6–8 e nota 11](https://www.scribd.com/document/823249685/What-Makes-a-Good-Image-Airbnb-Demand-Analytics-Leveraging-Interpretable-Image-Features) apresenta estes coeficientes para atributos padronizados. A cópia está hospedada por terceiros e exige login para mostrar o texto. Não pude certificar a identidade de todas as células com a edição final da revista.

| Atributo | [Versão inicial](https://higherbookings.com/wp-content/uploads/2018/09/How-Much-is-an-Image-Worth-Airbnb-Property-Demand-Analytics-Leveraging-A-Scalable-Image-Classification-Algorithm.pdf) | Manuscrito com 8,98% |
|---|---:|---:|
| Equilíbrio visual das cores à esquerda e à direita | 0,729 | 8,869 |
| Parcela de pixels de brilho elevado | 3,440 | 6,212 |
| Dispersão das intensidades | −2,721 | −4,897 |
| Predominância de matizes quentes | 0,824 | 4,715 |
| Saturação | 0,908 | 3,920 |
| Brilho médio | 1,592 | 3,434 |

A tabela traz seis dos doze atributos que o artigo estima: os cinco do grupo de cor e um do grupo de composição (equilíbrio visual das cores). Na versão inicial, dois atributos do grupo de figura e fundo (diferença de tamanho, 2,624, e diferença de cor, 2,201) têm coeficientes maiores que os de brilho médio, saturação e matiz quente. A versão inicial é cópia hospedada por terceiros.

**O que muda.** No segundo manuscrito, o coeficiente de brilho médio fica abaixo dos de saturação e matiz quente. Entre os seis desta tabela, o maior coeficiente do segundo manuscrito é o de equilíbrio visual das cores. A ordenação numérica não demonstra que as diferenças entre coeficientes sejam significativas. Nenhuma dessas análises identifica a sequência ideal de edição. Perder significância após incluir controles também não isola nem descarta o efeito do selo de verificação.

**Texto para o resumo**

> Na amostra estudada, anúncios com imagens verificadas apresentaram maior ocupação. Os atributos visuais foram analisados em conjunto e se associaram à demanda. Esses resultados orientam hipóteses para a produção de fotos. O ganho de uma edição individual no Brasil permanece desconhecido.

**Validação.** Separar as versões em E32, E33a e E33b. Manter cada número junto do desfecho e da versão. Retirar “o ganho vem da imagem, não do selo” e qualquer ordem obrigatória de ajustes baseada nos coeficientes.

### A04 · A nota estética dos pratos foi interpretada na escala errada

**Grave · Erro numérico e de comunicação · Confiança alta**  
Linhas 24, 157 e 400 · E43. O texto afirma que “um ponto é quase toda a faixa observada”.

No [artigo de Ma e colaboradores, 2025, pp. 127–130](https://www.jecr.org/sites/default/files/2025vol26no2_Paper3.pdf), a tabela 4 informa mínimo 3,4, máximo 6,3 e desvio-padrão 0,5. Logo, um ponto corresponde a **34,5% da amplitude** e a **dois desvios-padrão**. A figura 3 exibe também 3,0868, abaixo do mínimo tabulado. A causa da divergência não está esclarecida. Com qualquer dos dois mínimos, a frase original falha.

A tabela 5 modela o logaritmo natural de pedidos mais um. O coeficiente 0,145 é interpretado pelos autores como aproximadamente 14,5%. A transformação exponencial, `exp(0,145) − 1`, equivale a **15,60% na escala multiplicativa de pedidos + 1** do modelo. Converter isso em média de pedidos reais exigiria hipóteses adicionais. A análise posterior também indica variação conforme a nota inicial. Trocar 14,5% por 15,6% em uma promessa de venda repetiria o problema.

**Texto para o resumo e E43**

> Em 5.074 imagens de pratos de 71 restaurantes de uma plataforma chinesa, em uma área universitária e em um mês de 2021, melhores notas estéticas estimadas por um modelo se associaram a mais pedidos. A análise não separa o efeito de aquecer a luz, alterar a saturação ou trocar a foto. A magnitude não deve ser transferida para o iFood.

**Validação.** Deixar o coeficiente, a transformação, a variação da nota e a divergência entre figura e tabela apenas na nota técnica. Conferir se a linha 24 não atribui pedidos reais aos experimentos sobre intenção de compra.

### A05 · A tabela da revisão científica não mostra unanimidade

**Grave · Denominador incorreto · Confiança alta nas contagens da revisão (E01 e E03); média no que vem de E05**  
Linhas 13, 55–71, 179–205 e 358–362 · E01, E03 e E05.

Conferi visualmente a [tabela 5, p. 1469](https://link.springer.com/content/pdf/10.3758/s13423-024-02615-z.pdf#page=13) e a [figura 4, p. 1476](https://link.springer.com/content/pdf/10.3758/s13423-024-02615-z.pdf#page=20). A coluna de contagem indica quantos artigos estudaram a relação. As barras indicam quantos relataram cada direção. A figura mostra 84% dos 19 artigos para claro–positivo e 74% dos 19 para escuro–negativo, aproximadamente 16 e 14. Nenhum registrou a direção oposta nessas duas comparações. Isso é compatível com resultados sem direção definida nos demais.

Na tabela 7, tristeza aparece em 21 de 40 artigos que estudaram termos afetivos para azul. Calma ou relaxamento aparece em 19 de 40. A expressão “a mais ligada a tristeza” induz a erro. A revisão registra 75% para preto e 75% para cinza nos respectivos grupos de artigos. Esses percentuais não medem a proporção de consumidores que sentirá tristeza.

**Texto de substituição**

> Tons claros tenderam a associações mais positivas, e escuros a associações mais negativas. Para azul, coexistem associações com calma e tristeza. A categoria “escuro” teve resultado inconclusivo para potência na tabela 5, enquanto preto apresentou associação com potência alta. O efeito de escurecer uma fotografia requer teste específico.

**Validação.** Em cada percentual identificar se a unidade é artigo, participante, imagem ou venda. Na linha 183, substituir “garante energia” por “foi associado a alta ativação”. Trocar “peso / seriedade” por “potência percebida” e deixar seriedade e formalidade na coluna de interpretação profissional.

### A06 · O Brasil aparece nos metadados, mas fica fora da amostra publicada

**Grave · Generalização geográfica · Confiança alta na composição das amostras**  
Linhas 29, 45, 79–87, 281, 365, 428, 432 e 449 · E08.

A ressalva sobre a amostra de 30 nações está correta. Foi possível esclarecer os três levantamentos que a seção 6 deixou em aberto. A distinção importante é entre os locais descritos em um catálogo e os efetivamente incluídos em cada análise.

| Levantamento | Onde conferir | O Brasil está na amostra analisada? |
|---|---|---|
| 30 nações · Padrões globais | [Jonauskaite e colaboradores, 2020, figura 4](https://helda.helsinki.fi/server/api/core/bitstreams/9c8b18e0-3848-43f5-838b-5035438cfd12/content#page=16) | Não. A correlação média de 0,88 descreve as nações incluídas. |
| 31 países · Diferenças etárias | [Jonauskaite e colaboradores, 2024, tabela 7, pp. 290–291](https://nkonstantinou.com/publication/jonauskaite-bjp-2024/Jonauskaite-BJP-2024.pdf#page=16) | Não. A tabela identifica os países da análise por idade. |
| 37 nações · Lituânia no contexto global | [Lista completa no resumo da pesquisa de 2024](https://www.zurnalai.vu.lt/psichologija/en/article/view/34682) | Não. |
| 55 países · Amarelo e alegria | [Artigo de 2019, seção 2.1 e tabela 1, p. 3](https://nkonstantinou.com/publication/jonauskaite-jep-2019/Jonauskaite-JEP-2019.pdf#page=3) | Não. Portugal e Argentina constam da tabela. O Brasil aparece no [catálogo B2FIND](https://b2find.eudat.eu/dataset/9f593efb-3e4f-50a7-b4e4-8ffcee6a90f9), cuja cobertura é mais ampla que a lista publicada. |

O [registro de dados](https://www.swissubase.ch/en/catalogue/studies/13018/latest/datasets/981/1862/overview) ajuda a localizar o levantamento. Para interpretar o artigo, prevalece a tabela dos participantes incluídos. Na soma das 55 células obtive 6.624 pessoas, uma a menos que as 6.625 informadas no resumo e no método. Não determinei a origem da diferença. Ela não muda a lista de países.

**Substituição proposta**

> O Brasil não integra as quatro amostras internacionais conferidas. Use os padrões gerais como ponto de partida, sem pressupor a reação do público local. Também não identificamos neste levantamento uma estimativa de como nossas edições alteram reservas ou pedidos de clientes brasileiros.

**Validação.** Retirar “ausência total”, “única forma” e a descrição de Espanha e México como vizinhos geográficos do Brasil. Há estudos locais de perguntas próximas. Por exemplo, [Dantas e colaboradores](https://www.scielo.br/j/cta/a/nLW3NpJdZQcfbgwmtZwZ6hB/?format=pdf&lang=pt#page=1) avaliaram intenção de compra diante de embalagens de couve com 144 consumidores. Esse resultado não mede vendas decorrentes de uma foto de cardápio.

### A07 · Preferência por uma figura não é medida de atenção

**Grave · Confusão entre desfechos · Confiança alta no que vem de E15 e E18; média no que vem de E16, E17 e E19**  
Linhas 17, 123–135, 231–255, 267 e 451 · E15–E19.

[Schloss e Palmer, experimentos 1 a 4](https://palmerlab.berkeley.edu/pdf/Schloss%26Palmer%282011%29.pdf#page=1), separaram gosto pelo par, harmonia, semelhança e gosto pela cor da figura sobre o fundo. No experimento 4, os participantes avaliaram quanto gostavam da cor da figura. O teste não mediu quanto tempo levaram para encontrá-la, qual elemento olharam primeiro ou em qual anúncio clicaram. Laranja e azul superaram vizinhos específicos em uma comparação de preferência, o que não torna essa a única combinação oposta válida.

O [resumo original de Ou e Luo](https://onlinelibrary.wiley.com/doi/abs/10.1002/col.20208) confirma 1.431 pares obtidos de 54 cores em tela, sobre fundo cinza. Essa montagem não determina o tamanho ideal de uma manta ou o desempenho de um anúncio. A patente descreve uma implementação do modelo e não representa nova amostra independente.

**Texto para a abertura de 4.4 e 4.5**

> Para buscar unidade, comece por tons próximos e diferenças de claro e escuro. Para testar contraste, experimente também um acento de matiz distante. Avalie separadamente se as cores parecem pertencer ao mesmo conjunto, se a composição agrada e se o elemento importante é encontrado com facilidade. Compare as opções na aplicação final.

**Validação.** Renomear as tabelas para “Pontos de partida para compor” e “Combinações que pedem teste”. Para testar atenção, mostre uma versão por pessoa, com a mesma duração e tamanho. Peça que indique o primeiro elemento percebido ou encontre um alvo definido. Registre acerto e tempo. Pergunte pelo gosto em uma etapa separada. Uma resposta de preferência não substitui essas medidas.

### A08 · O teste atual não mede as duas promessas de “luxo por sombra”

**Grave · Falha de método · Confiança alta**  
Linhas 27, 261, 271, 281, 437–440 e 448 · R2, R6 e R10.

A pergunta “este lugar parece claro ou escuro?” não mede sofisticação, fidelidade ou intenção de reservar. Um período antes e outro depois também não separam foto, distribuição do anúncio, preço e sazonalidade. O documento já admite essa limitação no fim de R10, mas a introdução promete confirmação ou refutação. Ver os guias de [comparação antes e depois](https://www.gov.uk/guidance/before-and-after-study-comparative-studies) e [teste A/B](https://www.gov.uk/guidance/ab-testing-comparative-studies) do governo britânico. São guias do Office for Health Improvement and Disparities para avaliar produtos digitais de saúde; valem aqui como referência de método.

**Aplicação proposta.** Substituir R10 pelo protocolo da seção 3 deste parecer. Tratar as respostas de três pessoas como inspeção inicial para detectar problemas visíveis. Evitar inferir preferência de mercado.

**Validação.** O protocolo precisa permitir que uma versão pareça mais sofisticada e, simultaneamente, seja rejeitada por ocultar detalhes ou apresentar desempenho comercial inconclusivo.

### A09 · A luz do ambiente e a aparência da fotografia precisam de critérios próprios

**Grave · Variável mantida fixa e extrapolação · Confiança alta no que vem de E25 e das partes de leitura direta de E20 e E26; média no que vem de E27 e E31; baixa no que E26 traz de fonte secundária**  
Linhas 15, 97–109, 201–207, 214–226 e 382–388 · E20, E25–E27 e E31.

O [experimento de Royer e colaboradores citado em E31](https://www.pnnl.gov/publications/human-perceptions-colour-rendition-vary-average-fidelity-average-gamut-and-gamut-shape) manteve iluminância e cromaticidade nominais constantes. Com isso, não hierarquiza reprodução de cores e temperatura de cor. Um [segundo estudo do grupo](https://www.pnnl.gov/publications/human-perceptions-colour-rendition-different-chromaticities), com 33 observadores e 50 cenas, variou a cromaticidade e encontrou preferências dependentes da condição.

A [tabela 3 de Durak e colaboradores](https://yoksis.bilkent.edu.tr/pdf/files/10.1016-j.buildenv.2006.10.048.pdf) aponta dois arranjos para clareza a 500 lux, a luz geral e a iluminação das paredes. Para relaxamento e privacidade, aparece a luz indireta de sanca a 320 lux. Os pesquisadores mantiveram a temperatura de cor constante. Portanto, esse teste não resolve a alegação da linha 101 sobre a cor da lâmpada e a amplitude. A [revisão do NIST, seção 2.2](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir5119.pdf) relata uma comparação em maquete que variou, entre outros fatores, lâmpadas e difusores em conjunto. É preciso distinguir o tipo de iluminação do efeito isolado da sua cor.

A [revisão de Fotios](https://eprints.whiterose.ac.uk/98531/17/Fotios_2017_a_new_Kruithof_graph.pdf) dá apoio à cautela com a curva de Kruithof. Os valores aproximados de 300 e 500 lux pertencem às condições de avaliação de ambientes. Eles não definem a exposição do arquivo, o brilho da tela ou a iluminação adequada a qualquer quarto. Já o [estudo de von Castell e colaboradores](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0201976) encontrou 7,88 cm a mais na largura percebida ao variar as **paredes laterais** em realidade virtual. A parede oposta à janela no exemplo de R1 não é necessariamente lateral.

**Texto de substituição**

> Na captação, registre a direção e a distribuição da luz e verifique a cor de objetos conhecidos. Na edição, examine exposição, dominantes de cor, textura e transições. A preferência por uma fonte de luz depende da cena e da reprodução de cores. Uma aparência de amplitude pode ocorrer em certas condições. Preserve proporções e não use a edição para prometer mais espaço.

**Validação.** Em 4.3, indicar para cada linha se o resultado vem de sala real, simulação, foto ou convenção. Separar “clareza” de “limpeza”, termo que a lista de desfechos de Durak não inclui. Na linha 101, remover a frase sobre a cor da lâmpada ou delimitar a comparação em maquete. Tirar a parte comercial da linha 219 e encaminhá-la a A01.

### A10 · A correção de cor precisa de uma referência confiável

**Grave · Instruções incompatíveis · Confiança alta na distinção técnica**  
Linhas 113–119, 259–265, 273, 385–387 e 452 · R1, R3, R4 e R7.

Proibir qualquer mudança de matiz entra em conflito com corrigir uma dominante de iluminação. Uma toalha creme ou o reflexo especular de uma louça não são referências neutras confiáveis. A [documentação do Camera Raw](https://helpx.adobe.com/camera-raw/desktop/using/make-color-tonal-adjustments-camera.html) recomenda um neutro conhecido ou uma área branca com detalhe. [Wei, Li e Zhang, 2022](https://library.imaging.org/admin/apis/public/api/ist/website/downloadArticle/ei/34/15/COLOR-181#page=1), compararam a cena com a imagem sob 85 condições de luz. A neutralização total não é uma solução universal. Preferência do público por uma versão mais fria tampouco comprova fidelidade.

**Trecho pronto para R3, R4 e R7**

> Sempre que possível, faça uma foto de referência com cartão cinza neutro sob a luz do assunto. Em luz mista, confira as zonas separadamente. Sem cartão, use apenas uma superfície que você sabe ser neutra, com textura visível e sem estouro. Na dúvida, preserve a aparência documentada e solicite validação de quem conhece a cena. Corrija dominantes sem mudar a identidade da madeira, da pintura ou do alimento. Se todos os canais perderam detalhe na captura, refaça a foto ou use outra exposição real disponível.

**Validação.** Examinar lado a lado o arquivo inicial, a referência e a exportação. Conferir em ampliação real halos, textura e bordas. Em miniatura, conferir leitura e enquadramento. Comparar os acabamentos ou ingredientes com a referência física. No teste da comida, perguntar “quão fresca a comida parece?” e registrar “frescor percebido”. Uma imagem não permite determinar o estado real do alimento.

---

## 2. Ajustes de precisão e de aplicação

### A11 · O estudo citado para criatividade usou anagramas

**Moderado · Fonte aplicada à pergunta errada · Confiança alta no que vem de E10, E11 e E41; média no que vem de E12 e E13; baixa no que vem de E42 e E47**  
Linhas 31, 91, 155–167 e 367–370, 398–399 e 404 · E10–E13, E41, E42 e E47.

A [réplica de Steele](https://link.springer.com/content/pdf/10.3758/s13423-013-0548-3.pdf) mediu tempo de solução de anagramas. Não repetiu diretamente o teste de criatividade do [trabalho original](https://pubmed.ncbi.nlm.nih.gov/19197022/). O [estudo das celas](https://madoc.bib.uni-mannheim.de/48722/1/Genschow-Noll-W%C3%A4nke-Gersbach_Does%20Baker-Miller%20pink%20reduce_PsychCrimeLaw2015.pdf#page=1) mediu agressividade em homens detidos. O [registro citado em E42](https://forrt.org/flora-replication-atlas/doi/10.1016/j.appet.2011.12.023/) traz uma réplica de consumo de bebida com recipientes rotulados, situação diferente de ver vermelho e amarelo em uma peça publicitária.

**Correção.** “A réplica com anagramas não encontrou o efeito proposto para aquela tarefa. O efeito sobre criatividade não foi testado nessa réplica. Uma comparação de celas não encontrou vantagem do rosa para reduzir agressividade. Não há base suficiente aqui para prometer efeitos de cores sobre criatividade, calma ou apetite.”

**Validação.** Em vez de uma categoria única de “mito”, distinguir resultado não reproduzido, afirmação sem fonte rastreável e generalização além do que foi medido. A [Colorcom](https://www.colorcom.com/research/why-color-matters/) atribui os percentuais de reconhecimento e julgamento a terceiros. A página não traz método que permita validá-los.

### A12 · Cobertura do anúncio e montagem do cenário

**Moderado · Decisão de negócio tratada como consequência de estudo · Confiança alta nos limites; média na estimativa de 35%**  
Linhas 43, 143–149, 233–239, 267–275 e 438–439 · R5, R6 e R8.

O [estudo de He, Li e Wang](https://ideas.repec.org/a/eee/ijrema/v40y2023i4p760-780.html) compara conteúdos de capa em Nova York e São Francisco durante 16 noites de festas. O contexto restringe a aplicação dos 35%. A presença de elementos decorativos em fotos de imóveis distintos não responde ao que ocorrerá se um editor inserir objetos em uma imagem. O link do Sebrae usado para a faixa de 70% a 80% redirecionou para uma página geral.

**Correção.** “Na escolha de capa, teste a sala contra o diferencial real da acomodação, mantendo o restante do anúncio constante. Em quartos avulsos, mostre o espaço efetivamente contratado. Em pratos, verifique se a porção, os acompanhamentos e os limites do recipiente continuam identificáveis nos recortes da plataforma.”

**Validação.** Renomear branco, areia e caramelo como “base neutra com tons quentes”. O branco neutro não define o mesmo matiz que o caramelo. Em R5, registrar um acento como escolha de estilo. Em R8, substituir o percentual sem página confirmada pela conferência do recorte. Manter a aprovação de objetos soltos e da ordem das fotos como decisões do dono.

### A13 · O sinal de luxo tem condições específicas

**Moderado · Transferência entre produto, marca e hospedagem · Confiança alta para a ressalva; média no conteúdo dos artigos de E48 e E49; baixa na parte de E46 vista só em registro**  
Linhas 25–27, 165–171, 205, 277–279, 405 e 453 · E46, E48 e E49.

O [artigo de Zhou, Xiao, Yoon e Zhu](https://doi.org/10.1093/jcr/ucaf029) estuda a cor dos produtos e a percepção de tradição de marcas de luxo. A vantagem de baixa saturação enfraquece com fundação recente e pode se inverter quando a marca se posiciona como inovadora. O [experimento de Cho e Suh](https://www.frontiersin.org/articles/10.3389/fpsyg.2020.00296/pdf#page=1) variou a aplicação de cores em interiores comerciais. Nenhum desses resultados estabelece que escurecer a foto de um quarto ou dessaturar o logotipo de uma empresa nova eleve as reservas.

**Correção.** “Para uma marca que quer comunicar tradição, compare uma paleta de menor saturação com outra mais viva. Para inovação, considere a possibilidade inversa. Mantenha fiel a cor do produto. Teste a moldura visual da marca separadamente.”

**Validação.** Manter o mesmo produto, nome, tamanho e tipografia em ambas as opções. Perguntar por tradição, inovação, sofisticação e adequação ao negócio separadamente. Registrar a estratégia de identidade e produto em camadas como hipótese de design.

### A14 · Contraste e percepção de cor precisam ser conferidos por par

**Moderado · Escopo de norma e população · Confiança alta no que vem da norma (E23); média no percentual de cerca de 8% (E24)**  
Linhas 185, 239, 246, 277 e 380–381 · E23 e E24.

Para texto web comum, o critério 1.4.3 das [WCAG 2.2](https://www.w3.org/TR/WCAG22/) (nível AA) pede contraste de pelo menos 4,5 para 1. Para texto grande, 3 para 1. Na escrita latina, grande equivale a pelo menos 18 pt ou 14 pt em negrito. Marcas nominativas e logotipos têm exceção no critério 1.4.3. O critério 1.4.11 (nível AA) exige contraste de pelo menos 3 para 1 em relação às cores adjacentes para as partes visuais necessárias à identificação dos controles e dos gráficos, observadas as exceções da norma. Pelo critério 1.4.1 (nível A), a cor não pode ser o único sinal de informação. Não arredondar o resultado para aprovar.

**Recálculo executado** com luminância relativa em sRGB e a fórmula `(Lmaior + 0,05) / (Lmenor + 0,05)`. Valores exibidos com três casas.

| Par com branco #FFFFFF | Razão | Texto normal AA |
|---|---:|---|
| Vermelho #FF0000 | 3,998 | Reprova |
| Amarelo #FFFF00 | 1,074 | Reprova |
| Vermelho escuro #BD0000 | 6,638 | Passa |
| Ocre #765900 | 6,564 | Passa |

**Correção.** “Confirme o contraste dos códigos e do fundo reais, incluindo estados dos controles. Use rótulo, ícone ou forma além da cor.” Os dois exemplos escuros são alternativas testadas para contraste, sem força de regra estética.

**Validação.** Aplicar o [procedimento do W3C](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum) à combinação final. O [levantamento de Birch](https://pubmed.ncbi.nlm.nih.gov/22472762/) cita cerca de 8% entre homens de populações de origem europeia. Não mede quantos homens brasileiros confundem um par específico. Eliminar a estimativa da linha 246.

### A15 · Glossário, tons e qualidade fotográfica

**Moderado · Conceitos agregados indevidamente · Confiança alta**  
Linhas 47, 59, 67–77, 113, 195, 201–207 e 385.

- **Saturação e croma.** A [CIE, verbete 17-22-073](https://cie.co.at/eilvterm/17-22-073) relaciona saturação ao brilho da própria área. O [verbete 17-22-074](https://cie.co.at/eilvterm/17-22-074) relaciona croma ao brilho de uma referência acromática sob iluminação semelhante. Usar “vivacidade” como explicação informal e preservar o nome da medida de cada estudo.
- **Matiz quente, luz quente e edição.** Diferenciar cor do objeto, temperatura correlata da fonte em kelvin e parâmetro do balanço de branco. Lux mede iluminância incidente na superfície. Aumentar esse valor, clarear o arquivo e ajustar a cor do branco são operações diferentes.
- **Saturação média.** Em [Wilms e Oberfeld, resultados de valência](https://www.staff.uni-mainz.de/oberfeld/downloads/Wilms-Oberfeld2018_Article_ColorAndEmotionEffectsOfHueSat.pdf), o nível intermediário foi o mais agradável, em média, entre os três níveis cromáticos testados. Isso não especifica um valor de editor, nem prova que seja o melhor ajuste para obter calma. As médias por nível de saturação juntam todas as cores testadas; o artigo relata que o efeito muda conforme a claridade e o matiz.
- **Qualidade e naturalidade.** Na [equação 1 de Čadík e colaboradores](https://www.cg.tuwien.ac.at/research/publications/2008/CADIK-2008-EHD/CADIK-2008-EHD-Preprint.pdf), o desfecho é qualidade geral percebida no mapeamento de tons. O termo de brilho é 0,07 e não foi significativo. O de detalhe é 0,06 e teve p = 0,039. Os coeficientes não são parcelas percentuais. Corrigir E28 para “neste teste, contraste e cor tiveram coeficientes maiores que detalhe”. Reservar naturalidade para E29.

**Validação.** Verificar se cada ajuste de 4.2 indica o que muda, em que meio e com qual resultado observado. Nas linhas 65, 195 e 432, usar “sem perfil emocional específico nesta síntese” para bege, areia e creme. A [revisão do NIST, seção 2.2](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir5119.pdf) menciona pisos bege e painéis marfim em maquetes, inclusive em combinações com plantas e outros fatores. Isso impede afirmar que o bege nunca foi estudado. Não estabelece seu efeito isolado em fotos de hospedagem.

### A16 · A confiança precisa acompanhar cada conclusão

**Moderado · Rastreabilidade e independência · Confiança alta**  
Linhas 3–5, 13, 71, 293–299, 311–354 e 358–409.

A seção 5.1 exige leitura primária e confirmação independente para confiança alta. A própria [tabela 1 da revisão de 128 anos](https://pmc.ncbi.nlm.nih.gov/articles/PMC12325498/pdf/#page=13) inclui Adams e Osgood, Valdez e Mehrabian, Wilms e Oberfeld e o estudo de 30 nações. Contar a revisão e os estudos que ela reúne como confirmações independentes infla o apoio. Uma patente que reapresenta um modelo também não fornece nova validação experimental. Há ainda etiquetas intermediárias ausentes da escala definida.

**Correção pronta para 5.1**

> Para cada afirmação registramos o nível de acesso à fonte, a confiança na transcrição e a confiança na aplicação. Confirmamos a independência pelos dados e amostras utilizados. Um resultado pode ter transcrição segura e aplicação incerta. Indicamos quando a evidência vem de resumo, estudo primário, síntese com estudos sobrepostos, norma, orientação de plataforma ou prática profissional. As buscas sem resultado valem somente para o universo consultado.

**Validação.** Usar alta, média ou baixa com motivo em cada eixo. Em E32, por exemplo, há confiança alta na transcrição do número do resumo e baixa na previsão de ganho para um novo cliente brasileiro. Registrar em consultas futuras data, base, busca exata, filtros e razão de exclusão relevante. O inventário temático de 5.2 não permite repetir a busca original.

---

## 3. O que fazer na próxima produção

**Título sugerido para o estudo** — *Como escolher cor e luz em fotos de imóveis, pratos e marcas*. “Decidem” sugere um efeito determinante que os dados não demonstram.

### Dez decisões de trabalho

| Item | Parecer | O que o responsável pela entrega deve conferir |
|---|---|---|
| R1 | Substituir a ordem de edição | Usar o procedimento de A01. Se a captura perdeu detalhe essencial, procurar outra exposição ou refazer a foto. |
| R2 | Testar a sombra localizada | Comparar duas versões fiéis do mesmo arquivo. Não esconder defeitos, reduzir a área visível nem alterar a geometria. |
| R3 | Corrigir o método | Conferir fontes de luz distintas com referência conhecida. Remover a regra automática para três ou mais lâmpadas. |
| R4 | Manter o controle de naturalidade | Inspecionar halos, estouros e cor dos materiais. Permitir a correção de dominantes descrita em A10. |
| R5 | Manter como escolha de estilo | Usar apenas os objetos autorizados. Conferir com o anfitrião a montagem que o hóspede encontrará. |
| R6 | Oferecer como teste opcional | Usar as mesmas fotos. Variar apenas qual abre o anúncio e conferir como a capa é cortada nos dispositivos de destino. |
| R7 | Manter fidelidade e incluir transparência | Comparar com a porção entregue. Verificar a sinalização e a prévia do item conforme A02. Usar também a referência de cor descrita em A10. |
| R8 | Manter como ponto de partida | Experimentar janela lateral e rebatedor. Conferir textura e recorte. Retirar o percentual de ocupação do quadro até validar a fonte. |
| R9 | Separar estratégia e legibilidade | Perguntar se a cor combina com a proposta e distingue a marca. Medir o contraste no uso real. Remover a atribuição “lanche rápido” a E42. |
| R10 | Substituir o teste | Usar a ficha abaixo. Escolher uma pergunta e um indicador principal por teste. |

### Conferência do arquivo antes de exportar

| Etapa | Como examinar | Quando voltar à edição ou à captura |
|---|---|---|
| Original | No editor, amplie a 100%. Examine bordas, letras da embalagem e texturas que o cliente precisa distinguir. Compare com outra tomada, se houver. | Se o detalhe essencial já está ausente no original, interrompa o reforço de nitidez. Procure uma captura melhor. |
| Luz | Consulte o histograma por canal e os avisos de corte nas altas luzes e sombras. Confira a região marcada na foto. | Se uma superfície importante perdeu textura recuperável, ajuste-a. Um reflexo pontual em metal e um lençol inteiro sem detalhe exigem decisões diferentes. |
| Cor | Use o conta-gotas em uma referência neutra conhecida e confira materiais coloridos na mesma zona de luz. Compare antes e depois no mesmo monitor. | Se madeira, tecidos ou ingredientes mudaram de identidade, reveja o balanço de branco e a saturação. Não defina uma tolerância numérica de cor sem referência calibrada. |
| Arquivo entregue | Reabra a exportação em tamanho real e na miniatura da plataforma. Confira corte, bordas e o que acompanha a oferta. | Se a prévia remover parte essencial do produto, enganar sobre a porção ou esconder uma condição do espaço, troque o corte ou a foto. |
| Fidelidade digital | Ponha o original e a exportação lado a lado. Liste o que foi apagado, acrescentado ou trocado por edição. | Desfaça antes de publicar se a lista tiver defeito ou dano do imóvel apagado, algo acrescentado que não existe no lugar, ou ingrediente, quantidade ou acompanhamento do prato alterado. |
| Cor do arquivo | Exporte em sRGB, com o perfil gravado no arquivo. Reabra o arquivo exportado no mesmo computador e no mesmo monitor e compare com a versão do editor. | Se a cor mudar entre o editor e o arquivo exportado, confira se a exportação converteu as cores para sRGB e gravou o perfil no arquivo. Corrija a opção e exporte de novo. |

Para cada trabalho, guardar: o arquivo original, o arquivo entregue, uma foto de referência do prato ou do cômodo como ele é, a lista do que foi alterado por edição e a aprovação escrita do cliente.

### R10 · Como testar uma decisão de edição

**Pergunta do primeiro ensaio.** Preservar mais sombra natural nas dobras e laterais dos móveis faz o ambiente parecer mais sofisticado sem prejudicar a leitura do espaço? A consequência para as reservas é uma segunda pergunta.

**1. Fixe a diferença entre as imagens.** Parta da mesma captura. Na versão A, suavize a sombra local. Na B, preserve mais da sombra original. Mantenha iguais enquadramento, objetos, balanço de branco, exposição fora da região, tamanho e compressão. Salve a região ajustada e os parâmetros. Uma parede que muda de cor, um defeito encoberto ou uma área importante ilegível invalida a versão para publicação.

**2. Meça a percepção.** Sorteie uma versão por pessoa do público de interesse. Não anuncie o efeito esperado. Use o mesmo tempo de exibição, tamanho e condições de tela, na medida do possível. Registre eventuais diferenças. Peça primeiro uma descrição livre. Depois faça perguntas separadas em escala de 1 a 7.

| Pergunta | Extremos da escala | Decisão |
|---|---|---|
| Quão sofisticado parece este ambiente? | Nada sofisticado a muito sofisticado | Medida principal do ensaio visual. |
| Com que facilidade você distingue os móveis e os limites do espaço? | Muito difícil a muito fácil | Verifica se algum detalhe deixou de ser legível. |
| Quão claro parece o ambiente? | Muito escuro a muito claro | Ajuda a explicar o resultado. |
| Quanta confiança a foto inspira? | Nenhuma a muita | Identifica uma possível perda de credibilidade. |

Peça também que a pessoa identifique um detalhe visível nas duas fotos. Compare acertos. Para conferir **fidelidade**, recorra a alguém que conheça o local ou tenha uma referência verificável. A opinião de quem viu apenas a foto mede a aparência de autenticidade. Três avaliações podem revelar defeitos iniciais. Para comparar versões, registre quantas pessoas viram cada uma, a distribuição das notas, a diferença e a incerteza.

Para comparar duas versões por nota de 1 a 7, com uma versão por pessoa, é preciso supor quanto as notas variam. Com desvio-padrão entre 1,2 e 1,5, conte com 24 a 37 pessoas por versão para enxergar uma diferença de 1 ponto. Para 0,75 ponto, conte com 42 a 64 por versão. O desvio-padrão diz quanto as notas variam de uma pessoa para outra; depois do primeiro teste, troque a suposição pelo valor que você medir. Com três pessoas por versão, uma diferença real de 1 ponto passa despercebida cerca de nove vezes em dez.

Se não houver gente suficiente, há uma triagem mais barata, que troca o desenho do passo 2. Mostre as duas versões à mesma pessoa, em ordem sorteada e sem dizer qual é a nova nem o efeito esperado. Pergunte qual das duas ela escolhe na característica que o teste quer medir. Com 35 pessoas dá para confirmar uma preferência real de 75%: pelo menos 24 precisam escolher a mesma versão. Com 54, uma de 70%: pelo menos 35. A triagem serve só como filtro, porque quem vê as duas versões lado a lado nota diferenças que não notaria vendo uma só. Confirme o que importa com uma versão por pessoa.

**3. Meça o resultado comercial em separado.** Com autorização do cliente, escolha uma destas perguntas e confirme se o painel permite observar os dois componentes da taxa na mesma janela de tempo.

| Teste | O que varia | Exemplo de indicador principal |
|---|---|---|
| R2 · Tratamento da luz | Só a sombra da mesma foto de capa | Reservas confirmadas por mil impressões elegíveis do anúncio, se houver atribuição disponível. |
| R6 · Escolha da capa | Qual imagem abre a mesma galeria | Cliques na capa divididos pelas impressões. Acompanhar reservas em separado. |
| R7 · Apresentação do prato | Uma correção fiel de cada vez no mesmo prato | Sessões com pedido do prato divididas pelas sessões elegíveis que viram o item. |

Defina antes a janela de atribuição, a unidade de comparação, a taxa histórica, o menor ganho que pagaria o custo, a pior perda aceitável nos demais indicadores e o prazo. Planeje o tamanho da amostra conforme tráfego, variação e precisão necessária. Não encerre no primeiro dia favorável. Se o painel não mostrar o denominador, informe a contagem e a limitação. Não invente uma taxa.

**Ordem de grandeza, para não começar um teste que não pode terminar.** Os números abaixo valem para 5% de risco de alarme falso e 80% de chance de enxergar a diferença. Para distinguir uma taxa de 5% de uma de 7,5% são necessárias cerca de 1.500 sessões por versão. De 5% para 6%, cerca de 8.200. De 2% para 3%, cerca de 3.900. Para outros pares de taxas, use a regra de bolso: sessões por versão ≈ 16 × p × (1 − p) ÷ d². Nela, p é a média das duas taxas e d é a diferença entre elas, as duas escritas como fração (5% = 0,05). Se o volume previsto no prazo não chega perto disso, não rode o teste comercial. Decida pela percepção e pela fidelidade e registre *sem dados comerciais suficientes*. Outra saída é repetir o mesmo tipo de mudança em vários anúncios ou pratos, com autorização dos clientes. Nesse caso, compare A e B dentro de cada anúncio e só depois junte os resultados. Não some os totais de anúncios diferentes: anúncios com tráfego e taxa diferentes distorcem a soma. As tabelas completas estão no Anexo A.

- **Se a plataforma oferecer sorteio simultâneo**, distribua o público entre A e B e mantenha a mesma versão para cada pessoa. Confira a divisão do tráfego, preço, disponibilidade, promoções e alterações externas. Não duplique anúncios para forçar o teste.
- **Sem sorteio**, alterne períodos comparáveis em ordem A–B e B–A quando possível. Cubra os mesmos dias da semana. Registre feriados, estoque, preço, posição na busca e campanhas. Em hospedagem, registre também datas ainda reserváveis e antecedência. Identifique o resultado como observacional. O calendário, a posição e o esgotamento de vagas podem mudar a comparação.

**4. Decida antes de generalizar.** Confira os totais e a diferença entre taxas em pontos percentuais. Relate um intervalo de incerteza compatível com o desenho. Se as mesmas pessoas ou imóveis aparecerem mais de uma vez, considere a repetição na análise. Compare o intervalo com os limites definidos. Se ganhos e perdas relevantes continuarem plausíveis, registre “inconclusivo”. Uma versão que esconde um defeito fica fora da publicação mesmo se obtiver mais cliques.

**Exemplo fictício, com contas conferidas.** A teve 40 sessões com pedido em 800, ou 5%. B teve 52 em 1.300, ou 4%. O total de sessões com pedido cresceu 30%, e a taxa caiu 1 ponto percentual. A comparação dos totais sozinha levaria à decisão oposta. Esses dados não demonstram a causa da diferença. Aplicando o resto do passo 4: a diferença de B para A é de −1,0 ponto percentual, com intervalo de incerteza de cerca de −3,0 a +0,8. Suponha que o menor ganho que pagaria o custo, definido antes do teste, fosse de +0,5 ponto. Um ganho desse tamanho e uma perda de até 3 pontos continuam plausíveis; o registro é “inconclusivo”. A leitura pelos totais (B melhor) não vale, porque B teve mais sessões. A leitura pela taxa (B pior) não está demonstrada, porque o intervalo inclui o zero. Para distinguir 5% de 4% com segurança seriam necessárias cerca de 6.800 sessões por versão.

### Ficha para copiar em cada ensaio

| Campo | Registro |
|---|---|
| Identificação | Código do cliente, autorização, responsável, canal, período e arquivos A/B. |
| Escolha antes do teste | Pergunta, alteração única, controles, indicador principal, denominador e janela de atribuição. |
| Regra de decisão | Ganho mínimo útil, perdas toleráveis, amostra planejada, data de encerramento e motivos para interromper. |
| Conferência visual | Referência real, fidelidade, detalhes, recorte, direitos de uso e sinalização quando aplicável. |
| Execução | Forma de distribuição, resultados brutos por versão, diferenças externas e dados ausentes. |
| Leitura | Resultado por versão, diferença, incerteza, reclamações ou cancelamentos e limites de interpretação. |
| Próxima ação | Adotar, descartar ou repetir. Registrar o motivo e quem aprovou. |

Guarde só os dados autorizados e necessários. Para o relatório de resultados, use códigos de cliente e valores agregados.

### Texto sugerido para substituir 4.7

> Trabalhamos a luz, a cor e o enquadramento para que o cliente veja com clareza o que vai encontrar. Conferimos o resultado com uma referência real. Quando a plataforma permite e você autoriza, comparamos versões e acompanhamos os indicadores do anúncio. O efeito nas reservas ou nos pedidos depende de cada caso.

---

## 4. Conferência das 52 evidências

**Como consultar.** A linha de cada item na seção 5 do original é 357 mais o número do código. E01 fica na linha 358 e E52, na 409. Os links apontam para as fontes que ajudam a conferir ou corrigir cada entrada. Os achados A01 a A16 explicam o impacto das correções.

**Leitura direta**: conferi o trecho no texto, tabela, figura ou documento indicado. **Resumo**: conferi só o resumo publicado pelos autores ou pela revista. **Parcial**: parte do material ficou sem conferência, ou o acesso foi limitado. **Orientação**: regra ou recomendação de plataforma ou instituição. **Registro**: página de catálogo, base de dados ou atlas, sem o texto do estudo. **Divulgação**: texto de comunicação da instituição ou da empresa. **Prática profissional**: texto de profissional da área, sem estudo por trás. **Secundária**: fonte que relata o resultado de outra. Uma etiqueta vale para todas as fontes do registro. Duas etiquetas indicam que parte do material foi lida de um modo e parte de outro. Uma conferência direta da descrição de um estudo não equivale a reproduzir seus dados.

### Cor, emoção e generalizações · E01 a E14

| Código | Fonte e acesso | Resultado da conferência |
|---|---|---|
| E01 | [Jonauskaite e Mohr, 2025](https://link.springer.com/content/pdf/10.3758/s13423-024-02615-z.pdf#page=13) · Leitura direta | A revisão reúne 132 artigos, 42.266 participantes e 64 países. Na tabela 5, usar “inconclusivo” para a valência do vermelho. Tratar a equivalência entre verde-azulado e turquesa como aproximação. Conservar a distinção entre associação e emoção efetivamente sentida. |
| E02 | [Estudo de 30 nações](https://helda.helsinki.fi/server/api/core/bitstreams/9c8b18e0-3848-43f5-838b-5035438cfd12/content) · Leitura direta | Conferem 4.598 participantes, 22 línguas e 12 termos de cor. Os vínculos principais entre emoções e palavras são úteis. Evitar apresentá-los como respostas a fotografias ou a amostras com código de cor definido. |
| E03 | [E01, figura 4](https://link.springer.com/content/pdf/10.3758/s13423-024-02615-z.pdf#page=20) · Leitura direta | Corrigir o denominador. Dezenove artigos examinaram cada relação. As direções dominantes apareceram em 84% e 74%. Ver A05. |
| E04 | [Wilms e Oberfeld, resultados de valência](https://www.staff.uni-mainz.de/oberfeld/downloads/Wilms-Oberfeld2018_Article_ColorAndEmotionEffectsOfHueSat.pdf) · Leitura direta | 62 participantes, 27 estímulos cromáticos e três cinzas. Nas cores cromáticas, as médias de agrado foram 5,82 em saturação média, 5,52 em alta e 5,16 em baixa. As médias por nível de saturação juntam todas as cores testadas; o artigo relata que o efeito muda conforme a claridade e o matiz. O estudo não fixa um valor de edição ideal. Na linha 57, especificar que 12 pessoas não tiveram resposta de condutância da pele detectada pelo critério do teste. |
| E05 | [Valdez e Mehrabian](https://pubmed.ncbi.nlm.nih.gov/7996122/) e [Adams e Osgood](https://doi.org/10.1177/002202217300400201) · Parcial | O primeiro resumo indica coeficiente −0,76 para brilho e +0,32 para saturação na escala de dominância. O segundo trabalho consta em E01. Não revalidei seus coeficientes. Corrigir a contagem de fontes independentes. |
| E06 | [Roschk e colaboradores](https://ideas.repec.org/a/eee/jouret/v93y2017i2p228-240.html) · Resumo | Os 66 estudos abrangem também música e aroma. O resumo dá apoio a maior ativação com cores quentes e maior satisfação com frias no contexto estudado. A afirmação sobre amplitude de salas depende de outra fonte, não confirmada aqui. |
| E07 | [Schloss, Witzel e Lai](https://eprints.soton.ac.uk/438858/2/Schloss_et_al_2020_Blue_hues_don_t_bring_the_blues.pdf#page=1) · Leitura direta | Manter o efeito de controlar claridade e croma na comparação entre azul e amarelo. A conclusão diz respeito à associação com tristeza nos estímulos comparados. |
| E08 | [Estudo global, resultados e figura 4](https://helda.helsinki.fi/server/api/core/bitstreams/9c8b18e0-3848-43f5-838b-5035438cfd12/content#page=15) · Leitura direta e parcial | Correlação média 0,880, de 0,684 no Egito a 0,941 na Espanha. O classificador acertou 34,4%. O referencial de 9,7% vem de escolher sempre o país mais frequente, Azerbaijão. Substituir “ao acaso” por essa descrição; a expressão vem do próprio artigo, que chama os 9,7% de “random guessing rate”, taxa de adivinhação ao acaso. Não confirmei o resultado de Madden no artigo original. Ver A06. |
| E09 | [Palmer e Schloss](https://pmc.ncbi.nlm.nih.gov/articles/PMC2889342) e [apresentação dos autores](https://palmerlab.berkeley.edu/pdf/Palmer-VSS2010.pdf#page=1) · Leitura direta | Os 80% referem-se à parcela da variação entre médias de preferência do grupo explicada pelo índice de associações com objetos. Não predizem o gosto de 80% das pessoas. |
| E10 | [Genschow e colaboradores](https://madoc.bib.uni-mannheim.de/48722/1/Genschow-Noll-W%C3%A4nke-Gersbach_Does%20Baker-Miller%20pink%20reduce_PsychCrimeLaw2015.pdf#page=1) · Leitura direta | A amostra final incluiu 59 homens detidos. A comparação não demonstrou redução adicional de agressividade na cela rosa. Evitar generalizar para todo efeito calmante do rosa. |
| E11 | [Gnambs, 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7704521/pdf/#page=1) · Leitura direta | A meta-análise reúne 67 estimativas de 38 amostras. Após considerar o viés de publicação, sobra pouco apoio a um prejuízo de desempenho pela exposição ao vermelho. |
| E12 | [Lehmann, Elliot e Calin-Jageman](https://pubmed.ncbi.nlm.nih.gov/30282470/) · Resumo | Os efeitos médios padronizados de 0,26 e 0,13 correspondem a homens avaliando mulheres e mulheres avaliando homens, respectivamente. Há heterogeneidade. A conclusão sobre todos os estudos pré-registrados ficou sem confirmação. |
| E13 | [Steele, 2014](https://link.springer.com/content/pdf/10.3758/s13423-013-0548-3.pdf) · Resumo | A réplica focaliza a solução de anagramas. Retirar a afirmação de que ela repetiu diretamente a tarefa de criatividade. Ver A11. |
| E14 | [Elliot, 2015](https://www.frontiersin.org/articles/10.3389/fpsyg.2015.00368/full) · Leitura direta | Serve como alerta metodológico histórico. Datar a crítica. Uma revisão de 2015, sozinha, não permite descrever o estado atual de toda a área. |

### Combinações, espaço e acessibilidade · E15 a E24

| Código | Fonte e acesso | Resultado da conferência |
|---|---|---|
| E15 | [Schloss e Palmer, 2011](https://palmerlab.berkeley.edu/pdf/Schloss%26Palmer%282011%29.pdf#page=1) · Leitura direta | Os experimentos comparam avaliações de configurações de figura e fundo. A ordem importa nos 992 pares. A proximidade de matiz é pista para harmonia no arranjo testado. |
| E16 | [Ou e Luo](https://onlinelibrary.wiley.com/doi/abs/10.1002/col.20208) e [patente](https://patents.google.com/patent/US8427498B2/en) · Parcial | O resumo informa 1.431 pares derivados de 54 cores. Manter a descrição do modelo como ponto de partida. Não reconstruir as constantes a partir da patente. |
| E17 | [Experimentos de Schloss e Palmer](https://palmerlab.berkeley.edu/pdf/Schloss%26Palmer%282011%29.pdf#page=1) · Parcial | O resultado para laranja e azul depende das combinações vizinhas usadas como comparação. A tese complementar e a divergência histórica não foram revalidadas integralmente. Retirar a regra universal sobre destaque. |
| E18 | [Mesmo artigo, experimento 4](https://palmerlab.berkeley.edu/pdf/Schloss%26Palmer%282011%29.pdf#page=1) · Leitura direta | Preservar a distinção entre gostar da figura e gostar do par. A condição de fundo e figura importa. Não extrapolar para qualquer objeto em um interior real. |
| E19 | [Aksoy Özler e colaboradores](https://dergipark.org.tr/en/pub/gujs/article/1120440) · Resumo | 233 participantes avaliaram ambientes digitais com cobertura de 10%, 50% e 100%. O estudo não testou uma divisão simultânea de 60%, 30% e 10%. Manter como convenção. |
| E20 | [von Castell e colaboradores, figura 3](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0201976) · Leitura direta e parcial | A largura percebida aumentou em média 7,88 cm com paredes laterais claras na sala virtual. A afirmação sobre altura depende de [outro artigo](https://pubmed.ncbi.nlm.nih.gov/21830513/). Não atribuir o valor ao teto ou à edição de uma foto. |
| E21 | [Chevreul, capítulo II](https://www.gutenberg.org/cache/epub/76939/pg76939-images.html) · Leitura direta | A formulação histórica descreve o contraste simultâneo de cores contíguas. Os exemplos específicos de madeira, parede e tecido são interpretações aplicadas. Testar o acento sobre o fundo final. |
| E22 | [Szabó e colaboradores, artigo complementar](https://library.imaging.org/admin/apis/public/api/ist/website/downloadArticle/cgiv/4/1/art00004#page=1) · Parcial | O estudo permite discutir mudanças de harmonia sob iluminação diferente. A tese indicada no original não foi ratificada integralmente. Evitar prometer uma direção ou magnitude universal. |
| E23 | [WCAG 2.2](https://www.w3.org/TR/WCAG22/) · Leitura direta | Critérios 1.4.1, 1.4.3 e 1.4.11 conferidos. Para os dois exemplos originais, os valores aproximados estavam corretos. Completar escopo, exceções e pares alternativos conforme A14. |
| E24 | [Birch, 2012](https://pubmed.ncbi.nlm.nih.gov/22472762/) · Resumo | O percentual de aproximadamente 8% tem população de referência específica. Deficiência de visão de cores e falha ao ler um par de cores concreto são medidas diferentes. |

### Luz e fotografia · E25 a E31

| Código | Fonte e acesso | Resultado da conferência |
|---|---|---|
| E25 | [Fotios, seções 3.1 e 6](https://eprints.whiterose.ac.uk/98531/17/Fotios_2017_a_new_Kruithof_graph.pdf) e [Collins, NIST](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir5119.pdf) · Leitura direta | Entre os nove trabalhos considerados confiáveis pelo autor, cinco não apoiaram a curva de Kruithof, um ofereceu apoio parcial e três foram inconclusivos. Evitar fixar 500 lux para hospedagem. Collins, pp. 36–38, confirma o relato de menor brilho percebido a 2.700 K e o de flores e frutas nas condições estudadas. Não há motivo para mudar a regra da empresa. |
| E26 | [Durak e colaboradores](https://yoksis.bilkent.edu.tr/pdf/files/10.1016-j.buildenv.2006.10.048.pdf) e [Collins, pp. 2–3](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir5119.pdf) · Leitura direta e secundária | Conferem 100 estudantes, três arranjos e dois níveis, 500 e 320 lux. A tabela 3 inclui luz geral e nas paredes para clareza. Collins registra 96 observadores no estudo de Flynn. Não reabri o original de Flynn. |
| E27 | [Choy, TU Delft, 2009](https://repository.tudelft.nl/record/uuid%3A033d8f85-d9d4-4710-aae8-28eb12d2a19b) · Resumo | No ambiente testado, reduzir a temperatura de cor elevou o aconchego percebido. Aumentar a luminância da luz branca o reduziu. Manter a condição experimental. Não transformar o resultado em receita para escurecer o arquivo. |
| E28 | [Čadík e colaboradores, equação 1](https://www.cg.tuwien.ac.at/research/publications/2008/CADIK-2008-EHD/CADIK-2008-EHD-Preprint.pdf) · Leitura direta | A variável estimada é qualidade percebida. Incluir o termo de brilho ao descrever a equação inteira e retirar a afirmação de que detalhe não importa. Ver A15. |
| E29 | [Estudo sobre croma e matiz](https://research.tue.nl/en/publications/naturalness-and-image-quality-chroma-and-hue-variation-in-color-i/) e [estudo sobre saturação e claridade](https://research.tue.nl/en/publications/naturalness-and-image-quality-saturation-and-lightness-variation-/) · Resumo | Naturalidade e qualidade variaram conforme as transformações. Não há um aumento fixo de saturação aplicável a todos os alimentos, peles e materiais. |
| E30 | [Wei, Li e Zhang, 2022](https://library.imaging.org/admin/apis/public/api/ist/website/downloadArticle/ei/34/15/COLOR-181#page=1) · Leitura direta | A aparência de branco foi comparada entre cena e imagem em tela de celular sob 85 condições. Usar como apoio à adaptação incompleta. A pesquisa não define quanto aquecer uma foto comercial. |
| E31 | [Royer e colaboradores](https://www.pnnl.gov/publications/human-perceptions-colour-rendition-vary-average-fidelity-average-gamut-and-gamut-shape) e [estudo com outra cromaticidade](https://www.pnnl.gov/publications/human-perceptions-colour-rendition-different-chromaticities) · Resumo | A comparação com cromaticidade controlada não mede a prioridade relativa da temperatura. Manter as preferências por reprodução de cor no contexto de cada experimento. Não adotar limites técnicos de compra de lâmpadas com base nesta leitura. |

### Imóveis · E32 a E37

| Código | Fonte e acesso | Resultado da conferência |
|---|---|---|
| E32 | [Zhang e colaboradores, artigo publicado](https://doi.org/10.1287/mnsc.2021.4175) · Resumo | Conferem 7.423 imóveis, 16 meses e ocupação 8,98% maior (o resumo não diz se relativa ou em pontos percentuais; ver A03). O tratamento envolve imagens verificadas. O artigo não estima o efeito de editar a foto de um cliente específico. |
| E33 | [Documento inicial](https://higherbookings.com/wp-content/uploads/2018/09/How-Much-is-an-Image-Worth-Airbnb-Property-Demand-Analytics-Leveraging-A-Scalable-Image-Classification-Algorithm.pdf), [apêndice dos autores](https://www.contrib.andrew.cmu.edu/~psidhu/Airbnb_Image_Appendix_final.pdf#page=13) e [outro manuscrito](https://www.scribd.com/document/823249685/What-Makes-a-Good-Image-Airbnb-Demand-Analytics-Leveraging-Interpretable-Image-Features) · Leitura direta e parcial | Corrigir as definições e retirar a ordem de intervenção. As estimativas mudam entre versões. As células da tabela final da revista ainda exigem conferência. O documento inicial e o outro manuscrito são cópias hospedadas por terceiros; o segundo está no Scribd e exige login. Em 25/12/2026, o endereço do apêndice não abriu. Ver A01 e A03. |
| E34 | [He, Li e Wang, 2023](https://ideas.repec.org/a/eee/ijrema/v40y2023i4p760-780.html) · Resumo | A estimativa de 35% refere-se à taxa de reserva associada à sala como imagem de destaque na amostra de feriados. Não a aplicar como previsão em outros destinos ou períodos. |
| E35 | [Síntese da Universidade da Flórida Central](https://www.ucf.edu/hospitality-tourism/expectation-disconfirmation-the-hidden-menace-of-positive-airbnb-reviews/) · Divulgação | O mecanismo envolve expectativas criadas por avaliações, como a oferta de transporte. O trabalho não testa a inclusão digital de decoração. É um motivo indireto para cautela. |
| E36 | [Airbnb, orientação atualizada em 08/11/2024](https://www.airbnb.com/resources/hosting-homes/a/how-to-take-great-photos-for-your-listing-687) · Orientação | A página recomenda foto horizontal, recorte quadrado na busca, luz natural e flash desligado. Permite acender as luzes se a cena continuar escura. Conferir na prévia, pois a interface pode mudar. |
| E37 | [Photography for Real Estate](https://photographyforrealestate.net/do-you-shoot-with-interior-lights-on-or-off-2/) · Prática profissional | A discussão ajuda a tratar luz mista. Registrar a escolha de acender ou apagar conforme a cena. Evitar regra absoluta sobre fontes acesas. |

### Alimentação e plataformas · E38 a E45

| Código | Fonte e acesso | Resultado da conferência |
|---|---|---|
| E38 | [Spence, 2015](https://ora.ox.ac.uk/objects/uuid%3Acb02358e-38f9-40ce-bf1e-d2b139b421ff/files/mabb4febf3a660ec011dc7b144e62d636#page=1) · Leitura direta | O resumo afirma que a cor é a mais importante pista sensorial do próprio produto para formar a expectativa de sabor; no corpo do artigo, o autor atenua com a palavra *perhaps* (talvez). É a posição do autor em uma revisão de 2015 e trata de expectativa, não de pedidos. O efeito no sabor percebido depende do alimento e do contexto. A frase pode ser citada com esse alcance. Não a estender a todo prato, nem transformá-la em regra de edição ou em promessa de venda. |
| E39 | [Liu e colaboradores](https://ideas.repec.org/a/eee/jbrese/v151y2022icp366-378.html) e [comunicado da Ohio State](https://news.osu.edu/how-color-in-photos-can-make-food-look-tastier/) · Resumo e divulgação | Os grupos de 267 e 222 participantes julgaram imagens e intenção de compra. Proximidade visual e imaginar uma refeição em família reduziram o efeito observado em certas condições. Não converter em pedidos. |
| E40 | [Schlintl e Schienle, 2020](https://public-pages-files-2025.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2020.589826/pdf#page=1) · Leitura direta | Os dois experimentos reuniram 448 mulheres. Recolorir os doces reduziu a vontade de comer. O efeito do fundo não foi detectado naquele teste. Não concluir que o fundo seja irrelevante em geral. |
| E41 | [Spence, 2021](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2021.638703/full) · Leitura direta | A história popular do bife azul tem documentação insuficiente. O artigo não exclui todo efeito de luz, embalagem ou cor do alimento sobre o apetite. |
| E42 | [Atlas de replicações da FORRT](https://forrt.org/flora-replication-atlas/doi/10.1016/j.appet.2011.12.023/) · Registro | A página registra uma tentativa de réplica, de Dolezalova e colaboradores, em 2021, sem repetição do resultado sobre consumo de bebida. A combinação de vermelho e amarelo em logotipos é outra pergunta. |
| E43 | [Ma e colaboradores, tabelas 4 e 5](https://www.jecr.org/sites/default/files/2025vol26no2_Paper3.pdf) · Leitura direta | Confirmada a análise de 5.074 imagens e 506.553 pedidos. Corrigir amplitude e interpretação da transformação logarítmica. Ver A04. |
| E44 | [Guia fotográfico](https://expertphotography.com/food-photography-lighting/) e [Okuda e colaboradores](https://www.jstage.jst.go.jp/article/jlve/39/0/39_IEIJ150000561/_article/-char/en) · Prática profissional e resumo | A luz lateral ou de trás é uma opção de captação. No estudo com 20 participantes, a temperatura de cor mais alta favoreceu a avaliação dos pratos exibidos. A afirmação sobre embutidos abaixo de 3.000 K carece de fonte própria. |
| E45 | [iFood, uso de IA](https://institucional.ifood.com.br/clientes/foto-com-ia-ifood/) e [guia de parceiros](https://blog-parceiros.ifood.com.br/como-tirar-foto-de-comida-para-delivery/) · Orientação | Substituir a notícia como fonte principal das instruções do iFood. O que foi atribuído a Procon-SP e Idec permanece indireto. Conferir a versão cadastrada conforme A02. |

### Marca e alegações comerciais · E46 a E52

| Código | Fonte e acesso | Resultado da conferência |
|---|---|---|
| E46 | [Bottomley e Doyle](https://orca.cardiff.ac.uk/id/eprint/2579/) e [Labrecque e Milne](https://link.springer.com/doi/10.1007/s11747-010-0245-y) · Registro e resumo | O segundo artigo descreve quatro estudos sobre personalidade da marca. Não validei um dicionário universal de traços por cor. Usar adequação à categoria como pergunta de teste. |
| E47 | [Colorcom](https://www.colorcom.com/research/why-color-matters/) · Secundária | A página atribui os 80% à Loyola e o intervalo de 62% a 90% à CCICOLOR. Não apresenta método que permita reproduzir os resultados. A fonte primária continua sem confirmação. Retirar os números da argumentação. |
| E48 | [Zhou e colaboradores](https://doi.org/10.1093/jcr/ucaf029) e [Cho e Suh](https://www.frontiersin.org/articles/10.3389/fpsyg.2020.00296/pdf#page=1) · Resumo e leitura direta | Referência resolvida. *Journal of Consumer Research*, 52(6), 1232–1252, edição de abril de 2026, publicação eletrônica de 26/04/2025. [DOI 10.1093/jcr/ucaf029](https://doi.org/10.1093/jcr/ucaf029). Separar tradição do produto e cor de interiores de varejo. Ver A13. |
| E49 | [Pracejus, Olsen e O’Guinn](https://ideas.repec.org/a/oup/jconrs/v33y2006i1p82-90.html) · Resumo | O resumo trata o espaço vazio como recurso da publicidade cujo sentido vem da sua história. A ligação com prestígio depende do texto completo, que não foi lido. Não fixa quantidade ideal de espaço vazio em uma fotografia. |
| E50 | [Zillow, comunicado de 17/06/2025](https://zillow.mediaroom.com/2025-06-17-Ready-to-sell-These-paint-colors-can-boost-your-homes-sale-price) · Divulgação | Mais de 4.200 compradores recentes ou potenciais avaliaram cenários. Os resultados para tons específicos de amarelo e vermelho e para determinados cômodos não estabelecem uma penalidade permanente a todas as cores vivas. |
| E51 | [Link original](https://merchants.doordash.com/en-us/learning-center/photos) e [retrospectiva da DoorDash de 2024](https://merchants.doordash.com/en-us/learning-center/2024-restaurant-features-update) · Parcial | O link original redireciona para instruções. O trecho da retrospectiva, visto só em resultado de busca, atribui “até 44%” a dados de abril a junho de 2022 sobre vendas mensais de cardápios com fotos. Em 25/12/2026, a página da retrospectiva devolveu erro 404 (página não encontrada). Não obtive protocolo, amostra ou controles. Não usar como estimativa do efeito de melhorar fotos já existentes. |
| E52 | [BAM, comparação de anúncios](https://nowbam.com/can-4-twilight-photos-really-get-more-clicks-on-your-listings/) · Leitura direta | O relato compara 230 com 213 cliques, usando céus diferentes. Sem impressões comparáveis e isolamento do tratamento, as contagens não estabelecem ganho de taxa de cliques causado pelo crepúsculo. |

### As seis fontes adicionais da linha 413

- O [artigo sobre palavras e amostras de cor](https://doi.org/10.1177/2041669520902484) trata da forma de apresentar o estímulo. A [pesquisa sobre amarelo e clima](https://nkonstantinou.com/publication/jonauskaite-jep-2019/Jonauskaite-JEP-2019.pdf#page=3) delimita a análise de 55 países. Manter as duas perguntas separadas.
- A referência de [Alberts e Van der Geest](https://research.utwente.nl/en/publications/color-matters-color-as-trustworthiness-cue-in-web-sites/) trata de confiança inicial em sites. A checagem foi parcial. A preferência pelo azul não deve decidir sozinha a identidade de uma marca. [Küller e colaboradores](https://pubmed.ncbi.nlm.nih.gov/17050390/) estudaram ambientes reais de trabalho, com 988 participantes que concluíram as etapas. A aplicação a fotos de hospedagem é indireta.
- O [link atribuído ao Sebrae](https://sebrae.com.br/Sebrae/Portal%20Sebrae/Arquivos/ebook_sebrae_setor-alimenticio.pdf) redirecionou para uma página geral. No [guia da 99Food](https://99app.com/99food/restaurantes/guias/o-que-e-uma-boa-foto-de-prato/), o conteúdo principal apareceu em imagens que não pude validar em detalhe. Não usei esses dois links para sustentar uma proporção obrigatória de enquadramento.

---

## 5. Fechamento para a próxima versão

### Respostas às sete conclusões em aberto

| Linha | Decisão recomendada | Fundamento |
|---|---|---|
| 447 | Retirar a hierarquia de nitidez, luz, calor e saturação. | As medidas e os coeficientes não indicam ordem de edição. A01 e A03. |
| 448 | Testar a sombra localizada antes de adotá-la como padrão. | É possível ganhar sofisticação percebida e perder legibilidade. A08 e seção 3. |
| 449 | Usar padrões internacionais como referência inicial. | Os quatro conjuntos examinados não trazem uma estimativa brasileira. A06. |
| 450 | Preservar a cor real como requisito de fidelidade. | A superioridade comercial de uma paleta sobre todas as outras não foi demonstrada. A02, A10 e E38–E44. |
| 451 | Substituir a regra sobre cores opostas por testes distintos. | Harmonia, gosto e localização de um elemento são perguntas diferentes. A07. |
| 452 | Conferir o branco com uma referência da cena. | A preferência por uma versão não determina a reprodução mais fiel. A10 e E30. |
| 453 | Manter baixa saturação como alternativa ligada à tradição. | Inovação e contexto do produto podem mudar a direção do efeito. A13. |

### Decisões que cabem à empresa

1. **Estilo.** Autorizar um ensaio de sombra localizada ou manter a edição atual. Adotar o estilo de imediato deixa sem resposta a questão da legibilidade.
2. **Decoração.** Objeto inserido por edição não entra na foto publicada: a regra do Airbnb manda remover conteúdo em que a tecnologia digital acrescenta atributos que não fazem parte da acomodação. Objeto físico colocado para a foto entra se fizer parte da montagem que o hóspede vai encontrar. Definir como o anfitrião aprovará os objetos soltos. Recomendo que a foto publicada mostre a montagem real, com simulações reservadas para a proposta. Preservar a lista autorizada de manta, almofada, roupa de cama, tapete, vaso simples e livro.
3. **Escopo do serviço.** Decidir se a escolha da capa e da ordem das fotos entra como serviço adicional. Se entrar, definir quem faz a alteração e quem acompanha o teste.
4. **Dados.** Decidir se haverá acompanhamento de resultados mediante autorização. Sem acesso aos indicadores, limitar a entrega à qualidade e à fidelidade visuais.
5. **Acesso às fontes.** Buscar o texto editorial completo do estudo do Airbnb caso a empresa queira reproduzir a tabela final. Se a tabela for dispensável, o resumo e as definições técnicas bastam para a redação cautelosa proposta. A regra pública do iFood já foi localizada. O fluxo de publicação do parceiro ainda deve ser conferido antes do uso.
6. **Regra para o iFood.** Aprovar a regra de quatro itens proposta em A02 para o ajuste simples de foto real: ajuste fiel segue sem aviso; retoque que apaga, acrescenta ou troca algo leva o aviso; o que muda o que é entregue não se publica; foto de banco de imagens é tratada como ilustrativa. A alternativa mais cautelosa é pôr o aviso sempre que houver qualquer retoque. Para encerrar a dúvida, o restaurante, que é o titular da conta de parceiro, envia ao iFood a pergunta abaixo e guarda a resposta.

   > As fotos do nosso cardápio são do prato real. O fotógrafo faz apenas ajustes de luz, cor e corte para a foto ficar igual ao prato. Nesse caso é preciso escrever “imagem meramente ilustrativa”? Em que campo o aviso precisa aparecer para ser aceito? O aviso vale também para foto de banco de imagens?

7. **Regra de edição para imóveis.** Aprovar como regra fixa da empresa a regra de edição proposta em A02, no parágrafo “Imóveis”: não apagar nem disfarçar defeito ou dano do imóvel, não acrescentar o que não está lá e não alterar nada que faça o imóvel parecer diferente do que é.
8. **Testes sem volume.** Aceitar que, quando o volume previsto de acessos não chega aos números do Anexo A, a decisão sai da percepção e da fidelidade, sem teste comercial.
9. **Leitura jurídica.** Levar os arts. 30, 31, 36, 37, 38, 66, 67 e 69 do Código de Defesa do Consumidor a um advogado antes de fechar o texto dos contratos com clientes.

### Registro de continuidade

| Item | Estado em 24/12/2026 |
|---|---|
| Projeto | Cores, luz e emoções. Original *Cores luz e emoções.md*, versão 1.0. Parecer separado *Revisao-Cores-Luz-e-Emocoes.md*. |
| Critério | Orientação aplicável por uma pequena empresa brasileira. Fidelidade visual, transparência, utilidade prática e distinção entre evidência, hipótese e preferência. |
| Cobertura | Seções 1–6, E01–E52, R1–R10 e as sete conclusões finais. Leitura integral do anexo e checagem dirigida de fontes, com os limites da seção 4. |
| Achados | Um crítico, A01. Nove graves, A02 a A10. Seis moderados, A11 a A16. Todos com correção proposta. Nenhuma mudança aplicada ao original ou aprovada em nome da empresa. |
| Conferências concluídas | Definições e versões dos estudos, tabelas consultadas, exemplos numéricos, contraste de quatro pares e orientações públicas das plataformas. |
| Pendências | Quatro notas de origem, tabelas finais da revista em E33, constantes originais de E16, detalhes indicados como parciais na seção 4, livros mencionados na linha 430 e verificação no cadastro real. Não houve ensaio com pessoas, clientes ou anúncios. |
| Primeira ação na retomada | Na próxima cópia do estudo, revisar a linha 23 e localizar todas as ocorrências de “nitidez” e “iluminação desigual”. Conferir A01 e A03 em conjunto. Depois aplicar A02 à ficha de publicação e reavaliar A04 a A16 pelos mesmos códigos. Onde uma linha aparecer em mais de um achado, juntar as instruções antes de reescrever. O mapa está no Anexo B. |
| Correções de 25/12/2026 | Aplicadas as correções listadas na seção 7. O arquivo de 24/12/2026 foi preservado. Pendências novas: confirmar no texto completo do artigo do Airbnb se os 8,98% são aumento relativo; guardar o PDF do apêndice, que não abriu nessa data; obter a resposta do iFood sobre ajuste simples em foto real; conferir a página da tabela 1 no link de A16; abrir o novo endereço da documentação do Camera Raw. Esta versão não passou por leitura independente. |

**Critério para liberar o manual.** Resolver A01 a A10 ou retirar da versão de uso as instruções afetadas. Para cada recomendação mantida, o leitor deve conseguir identificar a mudança proposta, o resultado realmente medido, o limite da evidência e o modo de conferir a entrega. Os testes comerciais podem permanecer pendentes se as hipóteses estiverem identificadas e a comunicação ao cliente não prometer resultados.

---

## 6. Anexos

### Anexo A · Quantas pessoas ou acessos um teste precisa

Critério das quatro tabelas: 5% de risco de ver diferença onde não há e 80% de chance de enxergar a diferença quando ela existe. São os valores usuais. As tabelas 1 a 3 dão o menor número que chega a 80%. A tabela 4 dá o número a partir do qual a chance não cai mais abaixo de 80%; a explicação está junto da tabela.

**Tabela 1 · Teste comercial: sessões por versão para distinguir duas taxas**

| Taxa de partida | Taxa a distinguir | Sessões por versão |
|---|---|---:|
| 5% | 10% | 435 |
| 5% | 7,5% | 1.471 |
| 5% | 6% | 8.158 |
| 5% | 4% | 6.745 |
| 2% | 4% | 1.141 |
| 2% | 3% | 3.826 |
| 10% | 12% | 3.841 |

Para outros pares de taxas, a regra de bolso é: sessões por versão ≈ 16 × p × (1 − p) ÷ d², em que p é a média das duas taxas e d é a diferença entre elas, escritas como fração. Ela dá cerca de 2% a mais que a tabela (por exemplo, 1.500 no lugar de 1.471), o que é margem a favor.

**Tabela 2 · Nota de 1 a 7, uma versão por pessoa: pessoas por versão**

O desvio-padrão diz quanto as notas variam de uma pessoa para outra. Os valores 1,2 e 1,5 são suposições; depois do primeiro teste, use o que você medir.

| Desvio-padrão das notas | Diferença de 0,5 ponto | Diferença de 0,75 ponto | Diferença de 1 ponto |
|---|---:|---:|---:|
| 1,2 | 92 | 42 | 24 |
| 1,5 | 143 | 64 | 37 |

Regra de bolso: pessoas por versão ≈ 16 × (desvio-padrão ÷ diferença)². Ela fica a no máximo uma pessoa de distância dos valores da tabela, às vezes para menos; some uma pessoa ao resultado.

**Tabela 3 · Nota de 1 a 7, as mesmas pessoas avaliam as duas versões: pessoas no total**

Supõe que as duas notas da mesma pessoa andam juntas em grau médio (correlação de 0,5).

| Desvio-padrão das notas | Diferença de 0,5 ponto | Diferença de 0,75 ponto | Diferença de 1 ponto |
|---|---:|---:|---:|
| 1,2 | 48 | 23 | 14 |
| 1,5 | 73 | 34 | 20 |

**Tabela 4 · Pergunta de duas respostas (qual das duas versões): pessoas no total**

| Parcela real que prefere uma versão | Pessoas | A preferência se confirma com |
|---|---:|---|
| 75% | 35 | 24 ou mais escolhas iguais |
| 70% | 54 | 35 ou mais |
| 65% | 97 | 59 ou mais |
| 60% | 210 | 120 ou mais |

Em pergunta de duas respostas, a chance de enxergar a preferência sobe e desce conforme o número de pessoas cresce, porque as contagens são números inteiros. O primeiro número que chega a 80% é menor (30, 49, 90 e 199), mas com uma ou duas pessoas a mais a chance volta a cair. A tabela dá o número a partir do qual ela não cai mais.

**Três pessoas por versão.** Com diferença real de 1 ponto, a chance de enxergá-la é de 12,5% se o desvio-padrão for 1,2 e de 9,8% se for 1,5.

**Exemplo fictício da seção 3.** A: 40 em 800 (5,00%). B: 52 em 1.300 (4,00%). Diferença de B para A: −1,00 ponto percentual. Intervalo de 95%: de −2,85 a +0,85 pela fórmula-padrão, ou de −2,97 a +0,78 pelo método de Newcombe.

**Como as contas foram feitas e conferidas.** Na revisão de 25/12/2026, dois programas fizeram as contas. Um calculou as quatro tabelas, o caso de três pessoas e a simulação. O outro calculou o intervalo do exemplo. Tabela 1: fórmula-padrão para duas taxas, que trata a variação como uma curva em forma de sino; funciona bem com amostras grandes como estas. Tabelas 2 e 3: conta exata da chance do teste t, o teste usual para comparar médias. Tabela 4: teste binomial exato, que conta as chances sem aproximação. Calibração: para uma diferença de meio desvio-padrão, o programa dá 64 pessoas por grupo, e para 50% contra 60%, 388 por grupo; são valores de referência conhecidos, usados de memória, sem fonte aberta. Simulação com 200.000 repetições em seis casos das tabelas 1 a 3: a chance de enxergar a diferença ficou entre 80,2% e 82,0%. A simulação também repetiu os 12,5% das três pessoas por versão. Ela não cobre a Tabela 4, que já é conta exata, nem o intervalo do exemplo, calculado por duas fórmulas, nem a regra de bolso.

As fórmulas de tamanho de amostra, a regra de bolso e o método de Newcombe foram usados de memória, sem fonte aberta. As contas foram feitas por programa e repetidas por simulação nos casos indicados.

### Anexo B · Linhas do estudo citadas em dois ou mais achados

Tirado dos cabeçalhos de A01 a A15 (a linha que começa por “Linhas”). A16 fica fora porque cita faixas inteiras.

| Linha do estudo | Achados que a citam |
|---|---|
| 23 | A01, A03 |
| 27 | A03, A08, A13 |
| 29 | A02, A06 |
| 59 | A05, A15 |
| 67–71 | A05, A15 |
| 113 | A10, A15 |
| 119 | A01, A10 |
| 141 | A01, A03 |
| 157 | A04, A11 |
| 161 | A02, A11 |
| 165–167 | A11, A13 |
| 185 | A05, A14 |
| 195 | A05, A15 |
| 201–204 | A05, A09, A15 |
| 205 | A05, A09, A13, A15 |
| 206–207 | A09, A15 |
| 233–238 | A07, A12 |
| 239 | A07, A12, A14 |
| 246 | A07, A14 |
| 259 | A01, A03, A10 |
| 261 | A01, A08, A10 |
| 267 | A07, A12 |
| 269 | A02, A12 |
| 271 | A01, A08, A12 |
| 273 | A02, A10, A12 |
| 274–275 | A02, A12 |
| 277 | A13, A14 |
| 281 | A06, A08 |
| 285 | A01, A03 |
| 385 | A09, A10, A15 |
| 386–387 | A09, A10 |
| 390 | A01, A03 |
| 438 | A02, A08, A12 |
| 439 | A08, A12 |
| 447 | A01, A03 |

Total: 52 linhas em 35 trechos.

Recomendações citadas no cabeçalho de dois ou mais achados: R1 (A01, A10), R2 (A01, A08), R5 (A02, A12), R6 (A01, A08, A12), R7 (A02, A10) e R8 (A02, A12).

---

## 7. Registro das correções de 25/12/2026

Esta versão aplica ao parecer de 24/12/2026 as correções da revisão feita em 25/12/2026. A decisão de uso, os achados A01 a A16 e o critério de liberação não mudaram de sentido. O estudo original não veio com o pedido de revisão. Por isso, as linhas e os trechos do estudo que o parecer cita não foram conferidos.

### O que mudou

| Onde | O que mudou | Por quê |
|---|---|---|
| A02 · iFood, e a tabela de prioridades | O texto para E45 e R7 agora diz quando o iFood pede aviso, o que escrever, onde escrever, o que o restaurante arrisca e o que fazer com o ajuste simples de foto real. As medidas previstas pelo iFood estão por extenso. A expressão “retoques abrangidos” saiu. | O comunicado do iFood traz as frases de aviso e as punições, e o guia de parceiros exige o aviso na descrição para qualquer imagem de IA. O parecer não dizia qual retoque pede aviso. |
| A02 · Imóveis, a decisão 2 e a tabela de conferência | Entraram a cláusula do Airbnb sobre edição digital, as punições, a regra de edição e o item “Fidelidade digital”. | A página citada tem cláusula escrita sobre edição de falhas, danos e atributos, e ela não aparecia. |
| A02 · Brasil, e depois da tabela de conferência | Entraram os arts. 36, 38, 66, 67 e 69 do Código de Defesa do Consumidor e a lista do que guardar de cada trabalho. | Sugestão da revisão: quem patrocina a publicidade responde pela prova do que afirma. |
| A03 e E32 | O texto diz que o resumo publicado não informa se os 8,98% são aumento relativo ou pontos percentuais. A leitura relativa fica como a mais provável, com o cálculo da versão antiga. A tabela avisa que mostra seis dos doze atributos. | O resumo diz só “8.98% higher occupancy”. A versão inicial estima doze atributos, e dois dos que ficaram fora têm coeficientes maiores que os de brilho médio, saturação e matiz quente. |
| A14 | O critério 1.4.1 aparece como nível A, sem razão de contraste. O 1.4.3 e o 1.4.11 aparecem como nível AA. | A norma atribui o 4,5 para 1 só ao critério 1.4.3. |
| E38 | O registro conta que a frase forte está no resumo da fonte e diz com que alcance ela pode ser citada. | O resumo de Spence (2015) afirma que a cor é a pista mais importante para a expectativa de sabor. No corpo do artigo, o autor atenua. |
| Seção 1 · abertura, e oito cabeçalhos | Entraram as definições dos níveis de gravidade e de confiança. Em A01, A05, A07, A09, A11, A12, A13 e A14, o cabeçalho diz a que parte a confiança se refere. | Esses achados citam registros que o próprio parecer etiqueta como resumo, parcial, registro ou fonte secundária. |
| Seção 4 · etiquetas | As oito etiquetas de acesso foram definidas. Sete registros tiveram a etiqueta padronizada: E26, E29, E31, E35, E44, E47 e E50. | A tabela usava formas que não estavam definidas. |
| A01 e E33 | Entraram a descrição que a versão preliminar faz do atributo e o aviso de que o apêndice não abriu em 25/12/2026. | A fórmula do achado crítico depende de um endereço instável. |
| Seção 3 · protocolo de teste | Entraram os números mínimos para o teste comercial e para as notas, a triagem lado a lado e a aplicação do passo 4 ao exemplo. As tabelas estão no Anexo A. | O protocolo mandava planejar a amostra sem dar número, e o exemplo parava antes do intervalo. |
| Seção 3 · tabela das dez decisões, e registro de continuidade | R7 remete também a A10. A primeira ação manda juntar as instruções quando uma linha do estudo aparece em mais de um achado. O mapa está no Anexo B. | 52 linhas do estudo recebem instrução de dois ou mais achados. |
| A04, A08, A15, E04, E08 e E49 | Precisões pequenas: a área universitária e o período do estudo dos pratos; a origem dos dois guias britânicos; o alcance das médias de saturação; a origem da expressão “ao acaso”; o que o resumo de E49 diz. | São detalhes que a fonte traz e o parecer não trazia. Em E49, o parecer atribuía ao resumo uma palavra que não está nele. |
| Endereços | A06 e E08 usam o endereço do repositório Helda, que abre, já na página certa desse arquivo. A13 e E48 usam o DOI, que é o código permanente do artigo. A10 usa o endereço da Adobe sem a marcação regional. A03, E33 e E51 dizem o que é cópia de terceiros, o que exige login e o que saiu do ar. | Os endereços antigos não abriam, traziam resto de busca ou levavam a uma versão regional. |
| Seção 5 · decisões | Entraram as decisões 6 a 9. | As regras propostas dependem de aprovação da empresa. |

### O que foi aplicado por recomendação e depende de decisão da empresa

- A regra de quatro itens para o ajuste simples de foto no iFood (A02; decisão 6).
- A regra de edição para imóveis e o novo texto da decisão 2 (A02; decisão 7).
- As definições dos níveis de gravidade. São redação proposta; ajuste se o sentido pretendido era outro.
- A escala de confiança e os oito cabeçalhos reescritos por ela.
- Dois acréscimos que não corrigem defeito: a lista do que guardar de cada trabalho e o item “Cor do arquivo”. O segundo se apoia na especificação de cor do W3C para a web (CSS Color 4, ainda em rascunho), que trata o sRGB como espaço de cor padrão. Retire os dois se não quiser.

### O que não foi conferido

- Esta versão corrigida não passou por leitura independente. Passou só pelas checagens por programa: cada troca no lugar certo, citações entre aspas, etiquetas, tabelas e endereços. Duas leituras independentes começaram em 25/12/2026 e foram interrompidas antes de terminar.
- O novo endereço da documentação do Camera Raw (A10). O site da Adobe nega acesso automático. Abra o link uma vez para confirmar.
- A orientação da terceira coluna do item “Cor do arquivo”. É prática usual de edição, citada de memória.
- O aviso sobre a comparação lado a lado e a recomendação de comparar dentro de cada anúncio antes de juntar (seção 3). São prática usual de pesquisa, citada de memória.
- A página da tabela 1 no link de A16.
- Dezoito dos 89 endereços citados não abriram na revisão: o apêndice do artigo do Airbnb, o manuscrito no Scribd, as duas páginas da Adobe, a página da lei no site da Câmara (a lei foi lida no site do Planalto), a patente de E16, as fontes de E07, E10, E29, E46, E50, E51 e E52 e duas das seis fontes adicionais (Alberts e Van der Geest, e o guia da 99Food). O texto do parecer sobre esses pontos ficou como estava.
- Do artigo do Airbnb publicado em *Management Science*, só o resumo foi lido. A figura 4 da revisão de 128 anos é imagem e não foi vista.
