# Estado do projeto (26/12/2026)

Escrito pela sessão da NUVEM ao trocar de sessão, pela skill `continuar-projeto`. Ordem de leitura: `CLAUDE.md`, `COLABORACAO.md`,
este arquivo, `DECISOES.md`. As regras fixas estão no `CLAUDE.md`; aqui fica só o estado.

## Onde paramos
- **Método em uso:** Padrão 02 (`padroes/02-interiores-realismo/`), gerador OpenArt GPT Image 2.6, a foto original entra sem correção.
  Travas dos padrões 01, 01-en e 02 conferidas em 26/12/2026: todas ok.
- **Últimas imagens válidas da casa de teste** (cozinha e quarto, versão simples, Padrão 02): geradas em 24/12/2026.
  O quarto saiu com o pé do armário arredondado, igual ao original. O usuário disse "não quero o pé do armário arrendondado";
  `docs/geradores.md` registra que ele ficou com a versão de pé reto do teste de distorção. Ponto não reconciliado: perguntar antes de gerar o quarto de novo.
- **Três estudos entregues, todos para revisão, nenhum mudou o método:**
  - `docs/estudos/reports/Cores luz e emoções v2.md` (25/12; a 1.0 e os dois pareceres de revisão estão na mesma pasta).
    O parecer corrigido (`Revisao Cores luz e emoções v1 corrigida.md`) chegou depois da v2 e **ainda não foi aplicado a ela**.
  - `docs/estudos/reports/Câmera enquadramento e sensações.md` (26/12, versão 1.0).
  - `docs/estudos/reports/Imagem realista sem cara de IA.md` (26/12, versão 1.0).
  - Notas de pesquisa em `docs/estudos/research_notes/`. Roteiro obrigatório dos estudos: `docs/estudos/roteiro-pesquisador-profissional.md`.
- **Skill de troca de sessão:** `.claude/skills/continuar-projeto/` (26/12). Pacote para o usuário salvar na conta: `entregas/continuar-projeto.skill`.

## O que os estudos acharam e toca regras do projeto (decisão é do usuário; nada foi mudado)
- O gerador em uso refaz a imagem inteira; a OpenAI diz que parte idêntica exige colar os pixels originais por cima. Conflita com a regra
  "a IA não refaz a imagem inteira". O OpenArt não expõe máscara nem `complexity` para este modelo.
- De uma foto só, posição nova de câmera exige inventar o que a foto não registrou. "Perspectivas diferentes" fiéis = variações de enquadramento
  (geral, média, detalhe) ou outra foto real.
- "Luxo por ângulo e sombra": apoio fraco ou contrário para cômodos; fotos claras e com luz bem distribuída se ligam a mais procura (EUA, correlação).
- Decoração solta inserida por edição é o ponto mais sensível diante da regra do Airbnb sobre edição digital. iFood: imagem de IA pede aviso de ilustrativa.
- Cada estudo lista na seção 6 as decisões pendentes do usuário (9 em cores v2, 9 em câmera, 12 em imagem realista).

## Ofertas feitas e SEM RESPOSTA do usuário (não tratar como aprovadas; não gerar imagem sem o ok dele)
- Teste de um pedido mais curto na cozinha (uma imagem).
- Quarto com pé de armário reto, sem a correção de distorção (uma imagem).
- Teste "foto clara com sombra só em pontos" na cozinha (uma imagem).
- Voltar o título antigo do estudo de cores, se ele preferir.
- Aplicar o parecer corrigido ao estudo de cores (viraria versão 2.1).

## Testado e recusado (não tentar de novo sem ordem dele)
- Correção de distorção por cálculo (`ferramentas/endireitar.py`): "não inclua a correção de distorção no método" (24/12).
- Gerar de novo para corrigir defeito: recusado. Uma imagem por pedido; mandar a que sair e dizer o defeito.
- Colar estudo ou documento no chat: recusado. Só o arquivo.
- Versões antigas do método de fotos (anteriores ao Verti v2 e ao Padrão 01): descartadas, ver `DECISOES.md`.

## Próximos passos, em ordem
1. Esperar a avaliação do usuário sobre os três estudos e as decisões da seção 6 de cada um.
2. Se ele mandar revisão dos dois estudos novos, aplicar em versão nova (a anterior fica guardada), conferindo cada ponto na fonte.
3. Só com ordem dele: virar em regra ou em Padrão novo (03) o que ele aprovar dos estudos.
4. Versões completas e outros cômodos: o campo `realismo` do Padrão 02 só existe para cozinha-simples e quarto-simples.

## Pendências do usuário (antigas, ainda abertas)
- Aprovar ou não a luz corrigida do ChatGPT (gerador futuro).
- Pasta do Drive para originais e finais, e local privado para as fotos reais aprovadas.
- Nome da empresa (Verti é provisório) e ok nas propostas do fim do `CLAUDE.md`.
- Conta profissional do Instagram no Buffer (`docs/instagram.md`).
- Regras e fotos do iFood: a nuvem recebe 403; pedir prints ou abrir no PC.
- Autorização do dono do anúncio antes de publicar ou usar como portfólio as fotos da casa de teste.

## Onde estão os arquivos
- **No repositório (público):** método, padrões, estudos, decisões, skill. Nada de cliente.
- **Fora do repositório:** o pacote `casa1-finais.zip`. O usuário reenviou em 26/12/2026 e mandou guardar as fotos para usar quando ele pedir
  e ir acrescentando ao zip o que fizer sentido. Conteúdo hoje (34 arquivos): `orig/01.jpg` a `26.jpg` (originais), `r13/` e `r14/` (cozinha e quarto
  gerados e as comparações lado a lado). Na sessão ele é aberto numa pasta temporária fora do repositório, que some com a sessão.
  **Antes de fechar a sessão:** se houve criação nova, refazer o zip com ela e mandar ao usuário pelo chat. **Sessão nova:** se precisar das fotos,
  pedir o zip ao usuário. As imagens geradas também ficam na biblioteca do OpenArt (projeto "Personal Project").
- **OpenArt:** plano Plus, cerca de 6.285 créditos em 24/12 (cada imagem custa perto de 40). Receita em `docs/geradores.md`.
  As referências enviadas da cozinha e do quarto originais estão anotadas lá; se não estiverem, enviar a foto original de novo.

## Inconsistências conhecidas, não corrigidas
- `gerar.py` do Padrão 02 ainda descreve o ChatGPT como gerador (arquivo travado; só muda em padrão novo).
- O estudo de cores v2 chama de "ângulo e enquadramento" atributos do estudo do Airbnb que medem a posição do assunto no quadro.

## O PC (medido em 21/12/2026 pelo projeto Estudos)
Windows 11 Pro, i5-12400F, 32 GB de RAM, RTX 5060 Ti 16 GB, Blender 5.3.1, Python 3.12, ffmpeg 9.1, Drive em `G:`.
