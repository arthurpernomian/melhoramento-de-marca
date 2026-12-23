# Rodada 5 · resultado (23/12/2026), aguardando avaliação do usuário

Base fictícia (gerada por IA), arrumada uma vez só e igual em todas as versões. Gerador de imagens do ChatGPT pelo Codex, uma conversa limpa por versão,
1536 x 1024, **uma** amostra por condição. A versão do gerador não é exibida pela ferramenta. Pedidos literais em `pedidos/`; antes de cada um foi só
uma instrução em inglês mandando usar o gerador e salvar o arquivo.

| Versão | Pedido | Desvio mediano da base | L* p10 / p50 / p90 | Conferência |
|---|---|---|---|---|
| Base | | | 16 / 41 / 57 | |
| A | G, sem referência | 0,9 px | 21 / 51 / 70 | fiel, segue amarelada |
| B | G + 20 | 1,0 px | 20 / 49 / 71 | junta da cabeceira mais marcada, dobras reforçadas |
| C | G + 15 | 0,9 px | 22 / 53 / 70 | fiel, próxima de A |
| **B dirigida** | B + 20 | 1,0 px | 23 / 48 / 70 | **escolhida**: cabeceira, gaveta, nicho e muro iguais; lençol levemente lilás perto da janela |
| C dirigida | C + 15 | 0,8 px | 17 / 36 / 63 | **reprovada**: madeira mais clara e veio novo, puxador com cara de metal, trama e dobras inventadas no lençol |
| D | D + 20 | outro ângulo | | estudo de direção com IA: passagem ao lado da cama e lateral do criado foram supostas; tábuas da cabeceira mudaram |

- Desvio medido por pontos correspondentes entre base e versão. Ele mede posição, não prova que cor e textura são iguais.
- O texto G muda pouco com ou sem referência. A diferença grande veio dos pedidos dirigidos. Com uma amostra por condição, é só indício.
- O enquadramento torto continua, porque o método trava a câmera. Resolver exige nova captura.
- Escolha cega ainda não feita. Arquivos em `../testes/2026-12-23-r5-*.jpg`.
