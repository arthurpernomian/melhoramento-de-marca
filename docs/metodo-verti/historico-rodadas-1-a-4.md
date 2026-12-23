# Método das imagens: o que foi usado em cada rodada (23/12/2026)

Ferramenta de geração: gerador de imagens do ChatGPT (plano do usuário), chamado pelo Codex. Recebe fotos + um pedido em texto e devolve
uma imagem **nova**, de cerca de 1536 x 1024. Todas as fotos de partida até agora são fictícias, também geradas por IA.

| Rodada | Como foi feita | Avaliação do usuário |
|---|---|---|
| 1 | IA redesenha a foto; pedido só com regras de câmera | "pessimas. só a primeira estava decente" |
| 2 | IA redesenha a foto, com **uma referência do usuário** guiando luz e clima | "só após as referencias deram resultados satisfatórios"; depois, "aspecto não natural" |
| 3 | IA redesenha a foto; pedido por sentimento, cor contida, sem referência anexada | não enviada nem avaliada |
| 4 | Código próprio trata a foto; IA só em remendo | "horrivel", "amadora": **descartado** |

## Rodada 2, passo a passo
1. Imagem 1: a foto original, declarada como única fonte da verdade.
2. Imagem 2: uma referência do usuário, só para luz e clima.
3. Texto: o que preservar + ângulo e lente + direção de luz.
4. Gerar e comparar com a original no olho.

Pedido usado no quarto (original em inglês):

> IMAGE 1 is the real room and the only source of truth. IMAGE 2 is only a reference for light, mood and tonality: do not copy any object from
> it. Keep the same furniture, dark reddish-brown wood tone, headboard design with its top rail and flat panel, single-drawer nightstand with
> open shelf, beige curtains, half-louvred aluminium window, grey tiles, wall colour, bed and pillows. Only the loose clothes, cable and phone
> may be tidied away. Do not add furniture, plants, art, throws or lamps, do not enlarge the room, true verticals. Photograph this room again
> with much better photographic direction: camera 1.1 m high, two-point view, morning sun entering through the existing window and raking across
> the wall above the headboard and the naturally relaxed linen, the empty wall giving negative space in the upper right. Editorial
> interior/still-life photograph, shot on a full-frame camera with a prime lens: one directional low sun source, visible soft-edged shadows
> falling across surfaces, deep but open shadows, warm neutral palette of sand, linen and dark walnut, real fabric weave and wood grain, subtle
> film grain, calm negative space, one clear protagonist. Not CGI, not HDR, not evenly lit, no blown whites, no plastic smoothness. No people,
> text or logos. Landscape 3:2.

## Rodada 4 (descartada)
Remendo de IA sob os objetos, correção de inclinação, cor, clareamento por área e corte, tudo por código. Falhou porque clarear por cálculo
não cria luz: a foto continuou chapada, acinzentada, sem textura e com o enquadramento ruim da original.

## Problema em aberto
Refazer a imagem dá luz e ângulo de fotógrafo, mas redesenha detalhes e pode parecer IA. Só tratar preserva tudo, mas não salva foto ruim.
