---
name: continuar-projeto
description: Passa um projeto de uma sessão para outra sem perder nada e sem mudar o padrão aprovado. Use sempre que o usuário pedir para abrir, trocar, mudar ou continuar em outra sessão ("abra uma sessão nova", "vamos continuar em outra sessão", "a sessão ficou grande", "troque de sessão"), quando pedir para salvar o estado ou as decisões do projeto, quando a conversa ficar longa ou for resumida, e também no começo de qualquer sessão que retoma um projeto já existente ("continue o projeto", "onde paramos?"). Vale para qualquer projeto, não só código.
---

# Continuar o projeto em outra sessão

## Por que isto existe

Uma sessão não lembra da outra. O que fica só na conversa se perde quando a sessão troca, e o que a sessão nova não leu ela reinventa, quase sempre um pouco diferente. O usuário já perdeu padrão assim. Por isso a memória do projeto mora em arquivos do repositório, e a troca de sessão é um procedimento com conferência, não um resumo de cabeça.

Três coisas precisam atravessar a troca intactas:

1. **As decisões do usuário**, com a data e as palavras dele.
2. **A identidade do projeto**: tudo o que ele aprovou (estilo, regras, receitas, tom, formato, qualidade). É a referência fixa. Não muda sem pedido dele.
3. **O estado do trabalho**: o que foi feito, onde parou, o que falta e onde estão os arquivos.

## Os arquivos que guardam a memória

Use os que o projeto já tem; o `CLAUDE.md` do projeto diz quais são. Se algum faltar, crie no primeiro salvamento, com estes nomes:

| Papel | Nome padrão | O que guarda |
|---|---|---|
| Instruções | `CLAUDE.md` | O que é o projeto, as regras fixas e a ordem de leitura |
| Decisões | `DECISOES.md` | Cada decisão do usuário: data, palavras dele entre aspas, o que mudou |
| Estado | `docs/PROXIMA_SESSAO.md` | Feito, em andamento, onde parou, próximos passos, pendências do usuário, onde estão os arquivos |
| Padrões | pasta de padrões aprovados, se houver | O que foi aprovado, com trava de integridade quando existir |

`DECISOES.md` só cresce: acrescente no fim, nunca reescreva o que já está lá. As palavras do usuário entram como ele escreveu, porque a interpretação de uma sessão não pode virar a ordem dele na sessão seguinte. Quando anotar uma interpretação sua, diga que é sua.

## A. Durante qualquer sessão

- Toda decisão, mudança de regra, aprovação ou recusa do usuário vai para `DECISOES.md` **no mesmo dia**, antes de seguir com o trabalho. Uma regra nova que vale sempre também entra no `CLAUDE.md`.
- Antes de entregar algo, confira contra o que ele já aprovou. Se o trabalho novo contraria um padrão aprovado, pare e diga; não ajuste o padrão por conta própria.
- Padrão aprovado não se edita. Mudança pedida pelo usuário vira versão nova, e a antiga fica guardada.
- Nunca apague trabalho final pronto (vídeo, imagem, documento entregue), nem o original recebido. Na limpeza só sai o resto pesado.

## B. Ao fechar a sessão (antes de abrir a nova)

Siga na ordem. A sessão nova só é aberta depois do passo 6, porque ela vai ler o que estiver no repositório, não o que está nesta conversa.

1. **Tarefas em andamento.** Termine o que estiver a poucos minutos do fim. O resto, registre: o que é, em que ponto está, qual o próximo passo e o que ainda roda em segundo plano. Trabalho em segundo plano não acompanha a sessão nova; espere terminar ou anote que foi interrompido.
2. **Decisões.** Releia a conversa desde o último salvamento e confira se cada decisão do usuário está em `DECISOES.md`. Inclua as ofertas que você fez e ele não respondeu, marcadas como "sem resposta": a sessão nova não pode tratá-las como aprovadas.
3. **Estado.** Reescreva o arquivo de estado para que alguém que nunca viu a conversa consiga continuar: data, feito, em andamento (com o ponto exato), próximos passos em ordem, pendências do usuário, onde estão os arquivos (inclusive os que ficam fora do repositório e podem sumir), e o que foi testado e recusado, para não ser tentado de novo.
4. **Integridade.** Rode `python3 <pasta desta skill>/scripts/conferir_estado.py <raiz do projeto>`. Ele mostra arquivos da memória que faltam, travas de padrão que falharam, mudanças sem salvar e commits sem enviar. Trava que falha significa que um padrão aprovado foi alterado: recupere a versão aprovada pelo histórico do git e avise o usuário; não gere trava nova para esconder a diferença.
5. **Salvar.** Commit e push. Confira que o envio chegou (o script do passo 4, rodado de novo, deve terminar sem pendências). Sem repositório remoto, diga ao usuário que o estado só existe nesta máquina.
6. **Pedido de abertura.** Escreva o pedido curto da sessão nova pelo modelo abaixo. Ele aponta para os arquivos; não repete o conteúdo deles, porque cópia no pedido envelhece e disputa com o arquivo.
7. **Abrir.** Se houver ferramenta para criar sessão, abra com o mesmo repositório e o mesmo ambiente, e dê à sessão um título que siga a convenção do projeto. Sem a ferramenta, entregue o pedido ao usuário para ele colar numa sessão nova. Depois diga, em poucas linhas: o que foi salvo, o nome da sessão nova e o que ficou pendente.

### Modelo do pedido de abertura

```
Continue o projeto <nome>. Esta é uma sessão nova: você não lembra da anterior.
Antes de qualquer trabalho, leia nesta ordem: CLAUDE.md, <arquivo de estado>, DECISOES.md.
Rode a conferência da skill continuar-projeto (parte C) e me diga, em poucas linhas,
o que entendeu: onde paramos, o próximo passo e o que depende de mim.
Não mude nada que eu já aprovei. Próximo passo combinado: <uma frase>.
```

## C. Ao começar uma sessão que retoma um projeto

1. Atualize o repositório (`git pull`) e leia `CLAUDE.md`, o arquivo de estado e `DECISOES.md` inteiros. O resumo da conversa, quando existir, é atalho e pode estar errado; os arquivos mandam.
2. Rode `scripts/conferir_estado.py`. Se uma trava falhar ou houver trabalho sem salvar de outra sessão, avise antes de mexer.
3. Se o resumo e os arquivos se contradizem, vale a decisão mais recente e datada do usuário em `DECISOES.md`. Se continuar em dúvida, pergunte uma vez, mostrando as duas versões.
4. Diga ao usuário o que entendeu: onde parou, o próximo passo, o que depende dele. Só então trabalhe.

## Erros que esta skill existe para evitar

- Abrir a sessão nova antes do push: ela começa de um estado velho.
- Resumir uma decisão com palavras próprias e perder a condição que o usuário pôs.
- Tratar oferta sem resposta como aprovada.
- "Melhorar" um padrão aprovado ao retomar, porque pareceu razoável.
- Dizer que salvou sem conferir que o envio chegou.
