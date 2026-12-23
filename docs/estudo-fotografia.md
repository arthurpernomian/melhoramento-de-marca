# Estudo de fotografia, versão 2 (23/12/2026)

A versão 1 foi reprovada: "o estudo de fotografia está errado ou imcompleto". Ela só dizia onde pôr a câmera. Faltava o principal:
luz, sombra, cor e o sentimento que cada escolha passa. A versão 1 está no histórico do git.

**Objetivo (palavras do usuário):** "passar sentimento através de uma imagem usando angulo, luz, sombra", "uma imagem de luxo e minimalismo
sem alterar as características originais do imóvel", "que pareca uma imagem tirada por uma câmera profissional".
**Regras fixas:** sem texto na imagem; a IA não refaz a foto nem rosto.

## 1. O que as referências do usuário têm em comum (medido)
Medição da parte fotográfica de 10 recortes das referências, contra os testes. Claridade vai de 0 (preto) a 100 (branco).

| | Referências | Testes reprovados | Rodada 2 |
|---|---|---|---|
| Claridade mediana | 16 a 68 | 77 a 83 | 24 a 45 |
| Área em sombra | 15 a 92% | 6 a 15% | 34 a 56% |
| Intensidade de cor | 9 a 17 | 14 a 19 | 23 a 25 |

- O erro dos reprovados era **claridade sem sombra**. Espaço vazio eles até tinham (46 a 55%, contra 16 a 61%).
- A rodada 2 acertou a sombra, mas ficou **laranja demais**. Luxo aqui é cor contida.
- Amostra pequena, com recortes escolhidos à mão: serve de guia, não de lei.

## 2. Qual sentimento, com quais escolhas
Proposta de trabalho, tirada das referências e da prática de fotógrafos. Não é regra científica.

| Sentimento | Ângulo | Luz | Sombra |
|---|---|---|---|
| **Serenidade** | frontal, câmera baixa (~1 m), móvel no terço de baixo, parede vazia em cima | difusa, de um lado só | passagem longa e suave |
| **Intimidade** | na altura do colchão, perto | fraca, fim de tarde, rasante | mais da metade do quadro, com detalhe |
| **Ordem e amplitude** | diagonal, ~1,10 m, a partir do pé da cama | clara, da janela | curta; madeira escura como único peso |
| **Qualidade do material** | perto, lente longa | quase paralela à superfície | revela veio e trama |

## 3. O que faz parecer luxo minimalista
1. **Uma direção de luz.** Luz dura e estranha ao ambiente é "o jeito mais rápido" de parecer barato [1]. Luz de teto costuma sair chapada e dura [2].
2. **Sombra com detalhe.** Clarear tudo mata o clima [1]; a sombra guarda informação e cor [3].
3. **Lâmpada e janela misturadas** dão cor irregular [2]. Padrão: lâmpadas apagadas, só janela. Há quem prefira acesas [1] [4]:
   usar quando a luminária for parte do charme ou o cômodo não tiver janela.
4. **Contenção:** espaço vazio e poucos objetos [3]. Em embalagens, espaço vazio grande aumentou a percepção de luxo
   (experimento com 1.193 pessoas) [5]. É evidência de embalagem, não de imóvel.
5. **Cor contida:** parede neutra e quente, branco nunca estourado, no máximo uma cor forte (a madeira).
6. **Câmera baixa:** com pouco envolvimento de quem olha, produto visto de baixo foi mais bem avaliado e visto de cima, pior; com
   envolvimento moderado, venceu a altura dos olhos [6]. Por isso cama e prato não são fotografados de cima para baixo por padrão.
7. **Paredes retas** e mesma edição em todas as fotos do anúncio [3].

**Uma tensão real:** luz desigual e nas bordas foi ligada a relaxamento, e luz uniforme a sensação de espaço [7]. Foto escura passa
descanso, mas pode fazer um quarto pequeno parecer menor. Num anúncio: capa clara com sombra, e uma ou duas fotos íntimas depois.

## 4. Por que a foto de IA parece falsa
A IA que recebe a foto e devolve outra **redesenha todos os pontos**: textura lisa, vincos novos, veio de madeira inventado, rosto diferente.
Pedir "não mude nada" reduz, mas não impede. A solução é mudar o método.

## 5. Método de entrega (novo)
1. **A foto real é a base.** Endireitar e nivelar por geometria.
2. **Cor:** unificar a temperatura, parede neutra, madeira no tom real.
3. **Luz:** reforçar a direção que já existe, como o fotógrafo faz ao clarear e escurecer por área. Não criar sol nem lâmpada.
4. **IA só em remendo pequeno:** sob roupa ou cabo solto, dentro de uma máscara. O resto da foto não passa por ela.
5. **Rosto e pessoa:** só luz e cor. Nunca IA.
6. **Conferir** contra a original, objeto por objeto.

**Ângulo novo vem de foto nova.** Tratamento endireita e reenquadra, mas não anda pelo quarto. Para ter perspectivas diferentes sem inventar,
o anfitrião fotografa seguindo um guia nosso (ou nós vamos ao local). As imagens geradas servem para mostrar a ele que ângulo e luz buscar.

### Pedido ao anfitrião
Lâmpadas apagadas e cortina aberta; celular na lente 1x, apoiado, na altura do peito ou mais baixo; HDR ligado; cama esticada; sem flash. De cada cômodo:
diagonal dos dois cantos opostos à janela, frontal do móvel principal, na altura do colchão, e dois detalhes de perto. Repetir de manhã e no fim da tarde.

## 6. Teste do método
`testes/2026-12-23-r4-antes-e-depois.jpg`. A "foto real" do teste também é fictícia.
- A IA tocou **13,6%** da área: lençol sob as roupas e o cabo, e o objeto do criado-mudo. O resto vem da foto original.
- Mantidos: vincos, muro manchado, móveis, piso. Mudaram: inclinação (cerca de 8 graus em dois eixos), cor, luz e corte.
- Limite: a original é escura e pouco nítida, e isso aparece no fundo e ao ampliar. O corte de detalhe foi descartado por falta de definição.
- Tentar girar a câmera para o lado esticou a cama: reprovado, não usar.
- `testes/2026-12-23-r3-guia-sentimentos.jpg` são imagens geradas por IA. **Só guia de direção, nunca entrega.**
- Código em `pesquisa/tratamento-teste/`: as posições foram marcadas à mão para esta foto; ainda não serve para qualquer imagem.

## 7. Continua valendo
- Airbnb manda remover foto em que IA ou edição esconda defeito, crie algo ou represente mal o imóvel [8]. Mancha e vista ficam.
- Cada cômodo de várias perspectivas; horizontal; assunto no centro, porque a busca corta em quadrado [9].
- Comida: de frente para hambúrguer e pratos altos, 45 graus para quase tudo, de cima para pratos planos [10].
- Falta estudar: regras de foto do iFood.

## Fontes
Opinião de profissionais, lidas: [1] https://brentherrig.com/insights/articles/lighting-luxury-hospitality ·
[2] https://www.austinlaruephotography.com/architecturalphotographyblog/the-great-debate-should-you-photograph-your-project-with-lights-on-or-off ·
[3] https://jakesvisuals.net/journal/luxury-travel-photography/ · [4] https://www.hotelsfilmed.com/blog/lights-on-or-off
Pesquisa, só o resumo lido: [5] https://doi.org/10.1111/joss.70026 (2025) · [6] https://doi.org/10.1177/002224379202900406 (1992)
Pesquisa, só por resultado de busca: [7] estudos de Flynn, anos 1970, https://doi.org/10.1080/00994480.1973.10732231
Plataforma e outras: [8] https://www.airbnb.com/help/article/2895 ·
[9] https://www.airbnb.com/resources/hosting-homes/a/take-quality-photos-on-your-smartphone-221 ·
[10] https://expertphotography.com/best-camera-angles-food-photography (só pelo resultado da busca)
Os números e a tabela de sentimentos sem fonte ao lado são medição ou proposta nossa.
