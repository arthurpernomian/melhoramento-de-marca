# Decisões do usuário

## 23/12/2026
- **Negócio:** "Vamos criar uma empresa de melhoramento de marca. vou pegar imagens de airbnb que estão mau posicionadas e mau
  tiradas ou que não valorizam e reestruturar elas. Vou fazer isso em cardapios do ifood e penso no futuro ampliar para a
  criação de sites e criação de instagram."
- **Ambiente próprio:** "Eu estou usando o ambiente historias stickerman pelas conexoes e coisas que ele já tem, mas eu queria
  separar. clone tudo desse ambiente e crie um outro"
- **Repositório próprio:** "Crie um repositorio tambem"
- **Duas sessões:** "separe esse projeto em duas sessões. uma local e uma na nuvem ( que é essa). Ambas sao o mesmo projeto e vao
  conversar juntas, mas cada uma vai fazer o que faz melhor." e "A local é para tarefas mais pesadas normalmente e a na nuvem
  pesquisar e internet."
- **Permissões locais:** "Tem algumas sessões locais aqui que já tem algumas permissões a mais. quero que a nossa não tenha que se
  adaptar do zero. já pegue essas conexões de outros ambientes locais"
- **Plugin do Codex (OpenAI):** o usuário mandou `/plugin marketplace add openai/codex-plugin-cc` e
  `/plugin install codex@openai-codex`. Instalado na sessão da nuvem, versão 1.0.6. A máquina da nuvem é temporária: numa
  máquina nova, instalar de novo.
- **Repositório público:** criado pelo usuário como `arthurpernomian/melhoramento-de-marca`: "I made the public GitHub repository".
  Por isso, dados e fotos de clientes ficam só no Drive.
- **Permissões do PC (tarefa 001):** "A e B ok" (copiar as do `Recriando-videos`; liberar git sem push, ffmpeg, Python e Blender) e
  "C - Continuar perguntando os dois." (gerar imagem no OpenArt e `git push`).
- **Automação de Instagram:** "Vamos criar uma automação desse instagram". Conta e escopo a confirmar.
- **Instagram:** "O instagram é da empresa nova." O e-mail da empresa foi informado no chat e não entra aqui (repositório público).
- **OpenAI pelo plano do ChatGPT:** "Quero que você use o meu plano do gpt. Se esse não for o API, vamos usar outra". Caminho: Codex
  com login do ChatGPT. A chave de API da OpenAI fica sem uso, sem comprar créditos.
- **Fotos: ângulo e perspectiva, não só correção:** "Eu não quero que vc simplesmente melhore a foto. No estudo de fotografia voce deve
  ter estudado angulo de camera, como valorizar mais... essas coisas. Não quero que você altere os objetos e caracteristica originais,
  mas quero que voce coloque perspectivas diferentes". A receita rascunho 1 não foi aprovada.
- **Imagens de teste reprovadas:** "As imagens que você criou estão pessimas. só a primeira estava decente. Não tem só imagens de ambientes.
  o layout para sites e padrão de design eu gosto". Enviou 13 referências; ver `docs/referencia-visual.md`. Depois: "Monte outras imagens teste".
- **Estudo de fotografia reprovado:** "o estudo de fotografia está errado ou imcompleto. precisa ser melhorado. só após as referencias deram
  resultados satisfatórios."
- **Sem texto na imagem:** "quando você for gerar uma imagem para o cliente, nunca coloque texto na imagem. o texto é para o site."
- **Sentimento, luxo e minimalismo:** "Eu quero que voce entenda como passar sentimento através de uma imagem usando angulo, luz, sombra.
  quero que passe uma imagem de luxo e minimalismo sem alterar as características originais do imóvel"
- **Foto não pode parecer IA:** "as fotos de IA parece que tem um aspecto não natural. parece que ela reformula totalmente a imagem ou rosto da
  pessoa. isso eu não quero que aconteça. eu quero que pareca uma imagem tirada por uma câmera profissional e por um fotografo profissional"
- **Tratamento por código (rodada 4) reprovado e descartado:** "está horrivel. parece uma foto amadora. péssimo. descarte esse jeito que voce
  acabou de fazer." Pediu também: "Mande o método que você está usando para esse tratamento de imagens e criação da imagem reestruturada".
- **Método oficial das imagens: Verti v2.** O usuário enviou o método, o atlas em PDF e o kit: "Substitua por esse método e mande um teste para mim".
  Arquivos em `docs/metodo-verti/`. O método anterior ficou só como histórico.

- **23/12/2026, comparação de geradores:** "Roda o mesmo pedido no OpenArt para comparar". Resultado em `docs/metodo-verti/rodada-5.md`.
- **23/12/2026, gerador das imagens:** "Seguir com o ChatGPT". Gerador oficial: o do ChatGPT, pelo Codex, com o plano do usuário.
- **23/12/2026, objetos que agregam (muda a regra anterior de não acrescentar nada):** "O que eu gostei no teste da open art foi que ele adicionou a
  coberta na ponta da cama. eu gosto de objetos que agreguem a imagem, mas que não deixe mude características da imagem original. o que eu não quero
  é fazer uma imagem que não é a mesma que a realidade, mas esses objetos, corbertores estratégicos, um tapete, um vasinho, um travesseiro, almofada,
  fronha, testar conjunto de cama de cores diferentes..."
- **23/12/2026, decoração de referência:** "a 4, mas não coloque flor no vasinho. deixe um vasinhpo simples ou um livro."
- **24/12/2026, segunda opção de decoração:** "gostei da versão 1 também. Que é mais simples. Deixe a versão 1 como opção para ser usada também"
- **24/12/2026, primeiro teste com fotos reais:** o usuário indicou um anúncio público: "use as fotos dessa casa". Registro sem dados do anúncio em
  `docs/metodo-verti/rodada-7-fotos-reais.md`.
- **24/12/2026, avaliação da rodada 7:** "Não gostei da imagem 2 cozinha final. está com um aspecto de falso, não sei te falar exatamente o que é que da
  esse aspecto. Os elementos que tem na imagem e que são simples como banco, você pode mudar o lugar deles na foto reformada. um dos bancos está em baixo
  da mesa e o outro bem afastado dela. Crie duas versões de imagens, uma mais simples sem colocar ou colocando minimamente obejetos novos; no mesmo padrão
  da imagem 1 que você tinha me gerado lá em cima"
- **24/12/2026, Padrão 01 aprovado:** "Salve esse como o nosso primeiro padrão de montagem. Salve o passo a passo que usamos para chegarmos nesse
  resultado. Não quero que ele se perca ou fique diferente com o passar do tempo. de sugestões também para do que fazer para preservar as identidades que
  formos montando ao longo do tempo". Guia de pedidos com referências: `docs/como-pedir.md`.
- **24/12/2026, teste de gerador:** "Testa o Padrão 01 no GPT Image 2.6 do OpenArt". Registro em `docs/metodo-verti/rodada-9-padrao-01-no-openart.md`.
- **24/12/2026, gerador:** "usa a open art por enquanto. o que eu gostei da open art é a iluminação que não estão vibrantes e parecendo estouradas. no gpt a diferença é pouca da cor, mas tem um pouco de diferença. No futuro nós vamos usar o gpt então corrija isso". Substitui "Seguir com o ChatGPT". Receita e ajuste: `docs/geradores.md`.
- **24/12/2026, idioma dos pedidos:** "Quero que você sempre use o ingles americano na geração de imagens". Versão em inglês: `padroes/01-interiores-natural-en/`.
- **24/12/2026, estudos de realismo:** "acresente esses estudos na feração de imagens e gere as mesmas imagens da cozinha e quarto usando eles. não é para salvar esses estudos ainda. é um teste". Teste feito no ChatGPT e no OpenArt; estudos e textos não foram salvos aqui.
- **24/12/2026, imagem com erro:** "Se você notar que algum bug aconteceu, gere a imagem novamente no máximo duas vezes e concerte. se o bug persistir ou aparecerem outros, me mande mesmo assim para eu ver o que eu faço".
- **24/12/2026, sempre a foto original:** "Quando você gerar uma imagem. sempre use a imagem inicial como referencia. Eu não tenho certeza, mas parece que voce usou a imagem criada com IA e usou ela como base para criar a outra imagem. nunca faça isso". Conferido nos arquivos: da rodada 8 em diante (Padrão 01 incluído) tudo partiu da original; a segunda passada sobre imagem de IA só aconteceu na rodada 7, em cozinha e jantar.
- **24/12/2026, forno, verdade e método:** "deixe o forno com as letras inventadas. Eu nunca quero que você concorde comigo se for para me agradar. quero sempre a verdade. A imagem com bug, tirando esse defeito, parece um pouco melhor que a outra. A diferença parece minima para mim. além disso, as fotos que voce está usando para recriar são tiradas pelo celular e essas imagens acabam saindo um pouco distorcidas. antes da gente testar tirar a distorcão das imagens de referencia, adicione os estudos de realismo no nosso método". Feito: Padrão 02. O PDF dos estudos não entra aqui, porque o repositório é público e ele traz imagens de terceiros.
- **24/12/2026, comparações e quantidade:** "Sempre mande as comparações para mim lado a lado. não quero o pé do armário arrendondado. Não quero mais que você gere duas imagens corrigindo os bugs. só me mande a imagem que você gerar. está fazendo muitas imagens". Substitui a regra de refazer até duas vezes.
- **24/12/2026, distorção:** "não inclua a correção de distorção no método". O método segue sendo o Padrão 02, com a foto original sem correção prévia.
- **24/12/2026, estudo de cores:** "Quero que você faça um estudo de cores e iluminação e os sentimentos e sensações que isso passa. O que cada tom passa de emoção, cores que combinam, cores que não combinam...", seguindo o roteiro "Pesquisador Profissional" enviado por ele. Entregue em `docs/estudos/reports/Cores luz e emoções.md`. Não altera o método sem ordem dele.
- **24/12/2026, entrega de estudos:** "Eu já disse. NUNCA mande assim! so quero o arquivo". Estudos e documentos vão como arquivo, sem colar o texto no chat.
- **25/12/2026, revisão do estudo de cores:** o usuário enviou o parecer de revisão independente (`docs/estudos/reports/Revisao Cores luz e emoções v1.md`), sem outra instrução. Feito: versão 2.0 do estudo, com os 16 achados aplicados. Não altera o método sem ordem dele.
- **25/12/2026, dois estudos novos:** "Faça dois. Um estudo de posicionamento e enquadramento da camera. entenda posições que valorizam e qual sentimento/sensação ela passa. Luxo, minimalismo... esse estudo precisa ligar com o estudo de luz. Outro estudo sobre tratamento de imagem que não fique com cara de IA e pareca natural e realista. como preservar os objetos originais da imagem referencia. como montar um prompt para uma IA geradora de imagem. Aqui a gente já teve algumas conversas e decisões de como preservar esse aspecto realista e humano na imagem em vez do aspecto de IA. Use isso e vá além. Lembre de usar o arquivo do pesquisador profissional". Junto veio o parecer de revisão corrigido (`docs/estudos/reports/Revisao Cores luz e emoções v1 corrigida.md`). O roteiro está em `docs/estudos/roteiro-pesquisador-profissional.md`.
- **26/12/2026, skill de troca de sessão:** "quero criar uma skill para continuar os meus projetos em outra sessão. [...] Você vai abrir uma sessão nova para mim. as decisões e mudanças que eu fizer precisam ser salvas. quero manter a integridade do projeto para que mesmo mudando de sessão, ele continue igual e mantendo o padrão. Melhore esse prompt a fim de obter o melhor resultado e crie a skill". Feito: `.claude/skills/continuar-projeto/` (instruções e conferência automática) e o pacote `entregas/continuar-projeto.skill` para ele salvar na conta e valer em todos os projetos.
- **26/12/2026, pacote de fotos entre sessões:** o usuário reenviou o `casa1-finais.zip` e disse: "guarde as fotos para usar quando eu pedir. Quanto mais criações formos desenvlovendo, coloque o que fazer sentido no zip para irmos usando nas proximas sessões, já que voce não consegue guardar esse arquivo". Feito: regra no `CLAUDE.md`. Interpretação da sessão (não são palavras dele): "o que fizer sentido" = originais, imagens finais e comparações lado a lado; rascunhos e sobras ficam de fora.
