# Geradores de imagem

## Em uso: OpenArt, GPT Image 2.6 Sunburst (decisão do usuário, 24/12/2026)

> "usa a open art por enquanto. o que eu gostei da open art é a iluminação que não estão vibrantes e parecendo estouradas. no gpt a diferença é
> pouca da cor, mas tem um pouco de diferença. No futuro nós vamos usar o gpt então corrija isso"

- Modelo `gpt-image-2-6-sunburst`, `image2image`, foto original como única referência, 2k, qualidade média, PNG, `autoEnhancePrompt` desligado, uma imagem.
- Texto: `python3 gerar.py comodo.json | tail -n +3`, dentro de `padroes/02-interiores-realismo/`, sem mudar nada. Projeto "Personal Project", sem pasta.
- Custo real: 80 créditos em duas imagens (a tabela indicava 34 cada). Conferir o saldo antes e depois.

## Para o futuro: ChatGPT pelo Codex, com ajuste de luz e cor

O Padrão 01 continua travado e igual. Só no ChatGPT, acrescentar o parágrafo abaixo entre "Light" e "Camera". **Aguarda aprovação do usuário** nas imagens de teste.

> Exposure and color: expose for the light areas, slightly lower than normal, with a calm look. Walls, tiles, refrigerator, and sheets are neutral whites, with no pink, lilac, or blue, in very light gray with smooth tonal transitions, never pure white and never a flat uniform patch. Strong highlights only in the lamp or window reflection, when they already exist in the photo. Wood in the golden brown of the original photo, neither reddish nor grayish. Low saturation and soft shadows with detail.

Traduzido do texto testado em português; a versão em inglês deste parágrafo ainda não foi testada.

### Medidas (claridade L de 0 a 100; duas fotos, duas amostras novas de cada)

| Área | ChatGPT antes | OpenArt | ChatGPT ajustado |
|---|---|---|---|
| Azulejo | 82 | 80 | 78 e 79 |
| Geladeira | 78 | 75 | 71 e 73 |
| Lençol | 80 | 79 | 73 e 74 |
| Armário do quarto, tom amarelo (b) | 15,0 | 19,2 | 20,3 e 19,9 |

- Nenhuma versão tinha branco estourado de fato; a diferença era branco um pouco mais claro, com leve rosa, e madeira mais fria no quarto.
- Com o ajuste, os brancos ficaram um pouco mais escuros que os do OpenArt. Se parecer apagado, tirar "um pouco mais baixo que o normal".
- Falhas nas amostras: uma cozinha perdeu a faixa de comando acima da porta do forno; um quarto ficou com o guarda-roupa inclinado; a manta ganhou
  franja. Continua obrigatório conferir de perto cada imagem.

## Teste em inglês no OpenArt, com os estudos de realismo (24/12/2026)

- Quarto: uma correção; guarda-roupa quase no prumo e manta sem franja.
- Cozinha: duas correções. A primeira tirou o terceiro banquinho e refez o pé da mesa, mas criou emendas nos azulejos e canelou o painel liso da janela.
  A segunda corrigiu isso. Restou a marca do forno, que na foto original não dá para ler e sai com letras inventadas.
- O que resolveu: dizer a quantidade exata ("exactly two stools, never three") e descrever azulejo, janela e pé da mesa um por um.
- Custo: 118 créditos nas três imagens. Depois do teste, o usuário mandou incluir os estudos no método: Padrão 02.

## Teste: endireitar a foto original antes de gerar (24/12/2026, RECUSADO pelo usuário: não usar)
Mesmo texto do Padrão 02 e mesmo gerador; só a foto de entrada mudou, corrigida por cálculo com `ferramentas/endireitar.py`. Uma amostra por caso.

| | Tombo mediano sem correção | Com correção | Parte da foto mantida |
|---|---|---|---|
| Cozinha | 2,30° | 0,19° | 81% |
| Quarto | 0,87° | 0,10° | 70% |

- Ganho: geladeira, mesa e guarda-roupa retos. Perda: quadro mais fechado; no quarto somem o pé da cama e parte da cômoda.
- O corte precisa começar logo acima do móvel mais alto; o maior corte possível decepava o guarda-roupa.
- Quarto: pés do guarda-roupa saíram quadrados (na foto são cilíndricos). O usuário escolheu ficar com o pé reto.
- Gasto: 122 créditos nas 3 primeiras imagens; uma quarta foi gerada antes da ordem de não refazer.
