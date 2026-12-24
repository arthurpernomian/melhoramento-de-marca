# Geradores de imagem

## Em uso: OpenArt, GPT Image 2.6 Sunburst (decisão do usuário, 24/12/2026)

> "usa a open art por enquanto. o que eu gostei da open art é a iluminação que não estão vibrantes e parecendo estouradas. no gpt a diferença é
> pouca da cor, mas tem um pouco de diferença. No futuro nós vamos usar o gpt então corrija isso"

- Modelo `gpt-image-2-6-sunburst`, `image2image`, foto original como única referência, 2k, qualidade média, PNG, `autoEnhancePrompt` desligado, uma imagem.
- Texto: `python3 gerar.py comodo.json | tail -n +3`, dentro de `padroes/01-interiores-natural/`, sem mudar nada. Projeto "Personal Project", sem pasta.
- Custo real: 80 créditos em duas imagens (a tabela indicava 34 cada). Conferir o saldo antes e depois.

## Para o futuro: ChatGPT pelo Codex, com ajuste de luz e cor

O Padrão 01 continua travado e igual. Só no ChatGPT, acrescentar o parágrafo abaixo entre "Luz" e "Câmera". **Aguarda aprovação do usuário** nas imagens de teste.

> Exposição e cor: exponha para as áreas claras, um pouco mais baixo que o normal, com aparência calma. Paredes, azulejos, geladeira e lençóis são brancos neutros, sem rosa, lilás ou azul, em cinza muito claro com passagem suave de tom, nunca branco puro nem uma mancha uniforme. Brilho forte só no reflexo da lâmpada ou na janela, quando já existem na foto. Madeiras no castanho dourado da foto original, sem avermelhar nem acinzentar. Saturação baixa e sombras macias com detalhe.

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
