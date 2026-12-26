# Melhoramento de marca: instruções do projeto

**Toda sessão começa lendo, nesta ordem:** `COLABORACAO.md` (quem faz o quê), `docs/PROXIMA_SESSAO.md` (estado atual)
e `DECISOES.md` (o que o usuário decidiu, com data e as palavras dele).

**Troca de sessão:** seguir a skill `continuar-projeto` (`.claude/skills/continuar-projeto/SKILL.md`), criada a pedido do usuário em 26/12/2026.

## O que é
Empresa de melhoramento de marca.
1. **Agora:** fotos de anúncios do Airbnb mal tiradas, mal posicionadas ou que não valorizam o imóvel.
2. **Agora:** cardápios do iFood.
3. **Futuro:** criação de sites e de Instagram.

## Regras
- Decisão do usuário vai para `DECISOES.md` no mesmo dia, com data e as palavras dele.
- O que ele aprovar (estilo, formato, tom, receita de edição) vira referência fixa. Não mudar sem pedido.
- Nunca apagar trabalho final pronto. A imagem original recebida também nunca é sobrescrita.
- **Este repositório é público.** Nada de cliente aqui: foto, nome, endereço, link de anúncio, contato, preço ou proposta.
  Tudo isso fica no Google Drive.
- **Imagem para cliente nunca leva texto** (nem título, preço, logo ou etiqueta). O texto é do site (usuário, 23/12/2026).
- **Direção das fotos:** luxo e minimalismo por ângulo, luz e sombra, sem alterar as características originais do imóvel
  (usuário, 23/12/2026).
- **A foto real é a base; a IA não refaz a imagem inteira nem rosto de pessoa.** O resultado precisa parecer câmera e fotógrafo
  profissionais (usuário, 23/12/2026).
- **Decoração solta pode entrar** (manta, almofada, fronha, roupa de cama de outra cor, tapete, vaso), desde que não mude o imóvel nem os móveis
  (usuário, 23/12/2026). Referência aprovada: composição 4, **sem flor no vaso**
  (vaso simples vazio ou um livro). Segunda opção aprovada, mais simples: composição 1 (cama branca e manta areia). Pedido em `docs/metodo-verti/rodada-6-decoracao.md`.
- **Duas versões por foto:** simples (nenhum ou mínimo objeto novo) e completa. Móveis soltos, como bancos, podem mudar de lugar
  (usuário, 24/12/2026). Receita: Padrão 01.
- **MÉTODO EM USO: Padrão 02**, `padroes/02-interiores-realismo/PADRAO.md` (usuário, 24/12/2026: "adicione os estudos de realismo no nosso método").
  É o Padrão 01 em inglês com os estudos de realismo; o 01 fica guardado, sem alteração.
- **Sempre a verdade:** "Eu nunca quero que você concorde comigo se for para me agradar. quero sempre a verdade" (usuário, 24/12/2026).
  Conferir antes de concordar; dizer defeitos e discordâncias com clareza.
- **PADRÃO 01 APROVADO (usuário, 24/12/2026):** `padroes/01-interiores-natural/PADRAO.md`. Base do Padrão 02; não editar os textos. Tem prioridade sobre os pedidos antigos. Padrão aprovado não se altera; regras em `padroes/README.md`.
- **Pedido de geração de imagem sempre em inglês americano** (usuário, 24/12/2026: "Quero que você sempre use o ingles americano na geração de
  imagens"), em qualquer gerador. Usar o `gerar.py` do Padrão 02. A conversa e os documentos seguem em português.
- **Toda geração parte da foto original recebida, nunca de uma imagem feita com IA**, inclusive ao refazer uma imagem com erro
  (usuário, 24/12/2026: "sempre use a imagem inicial como referencia [...] nunca faça isso").
- **Uma imagem por pedido:** não gerar de novo para corrigir erro. Mandar a imagem que sair e dizer qual é o defeito (usuário, 24/12/2026: "só me mande a imagem que você gerar").
- **Estudo, relatório ou documento: mandar só o arquivo.** Nunca colar o conteúdo no chat (usuário, 24/12/2026: "NUNCA mande assim! so quero o arquivo").
- **Comparações sempre lado a lado**, numa imagem só (usuário, 24/12/2026).
- **Gerador em uso:** OpenArt, GPT Image 2.6 (usuário, 24/12/2026). Receita em `docs/geradores.md`.
- **Método de base das imagens:** `docs/metodo-verti/metodo-v2.md` (usuário, 23/12/2026). Pedidos prontos em `docs/metodo-verti/pedidos/`.
  Não mudar os textos dos pedidos sem ordem do usuário. As 10 referências e o PDF são de terceiros: não entram neste repositório público.
- **Pacote de fotos (usuário, 26/12/2026):** as fotos ficam guardadas para usar só quando ele pedir. A sessão não guarda arquivo e o repositório é
  público, então o pacote viaja pelo chat: ao criar algo que valha (final, comparação lado a lado, original novo), incluir no zip e, antes de fechar
  a sessão, mandar o zip atualizado ao usuário. A sessão nova pede o zip se precisar das fotos. Detalhes em `docs/PROXIMA_SESSAO.md`.
- Segredos (chaves, tokens) nunca vão para o repositório nem para o chat.
- Arquivos pesados não vão para o git (ver `COLABORACAO.md`, parte 7).

## Propostas, aguardando o ok do usuário (23/12/2026)
- **Melhorar sem inventar:** corrigir luz, cor, enquadramento, perspectiva e bagunça solta. Não criar cômodo, vista, móvel,
  ingrediente ou porção que não existe: quem compra compararia com o real, e o anfitrião ou restaurante é quem responderia.
- **Imagem de terceiros:** antes de publicar ou usar como portfólio, ter a autorização do dono do anúncio.
- **Decoração na foto publicada:** o anfitrião precisa ter os objetos no quarto antes de publicar. Enquanto não tiver, a imagem é proposta de decoração.
