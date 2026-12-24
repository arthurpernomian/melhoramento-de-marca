# Padrão 01 · Interiores natural

Aprovado pelo usuário em 24/12/2026: "Salve esse como o nosso primeiro padrão de montagem. Salve o passo a passo que usamos para chegarmos nesse
resultado. Não quero que ele se perca ou fique diferente com o passar do tempo."

**Em uma frase:** a mesma foto, no mesmo dia, depois de alguém arrumar o cômodo e um fotógrafo de interiores clicar.

## Passo a passo
1. **Receber as fotos.** Guardar as originais sem alterar. Nada de cliente no repositório público.
2. **Escolher** as que têm mais a ganhar: cômodo principal, bom ângulo, bagunça ou luz ruim que dá para resolver.
3. **Olhar de perto e listar o que é fixo:** paredes, piso, janelas, vista, móveis, eletrodomésticos, fechaduras, tomadas. Escrever quantidade, cor e
   desenho. Detalhar o que costuma sair errado: frente do forno, maçanetas, pés de mesa.
4. **Decidir a arrumação:** o que sai, o que se ajeita e que móvel solto muda de lugar (banco, cadeira). Quantidade e modelo não mudam.
5. **Definir as duas versões:**
   - *Simples:* nenhum ou quase nenhum objeto novo. Cama branca com manta areia.
   - *Completa:* poucos objetos em aveia, areia, cinza-quente e cerâmica clara. Vaso vazio ou livro liso. **Nunca flor.**
6. **Dizer qual é a luz real:** `janela`, `lampada` (cena noturna) ou `ambiente`, em `luz.json`. Noite continua noite.
7. **Montar o arquivo do cômodo** copiando um de `exemplos/` e gerar com `gerar.py`, sempre a partir da foto original.
8. **Conferir ampliado**, lado a lado com a original (lista abaixo).
9. **Se houver erro:** detalhar melhor aquele item na lista de fixos e gerar de novo **da original**. Não passar a imagem da IA outra vez pela IA.
10. **Entregar** antes e depois e as finais, sem texto na imagem, contando as diferenças que ficaram.

## Conferência antes de entregar
- [ ] Mesmo cômodo, tamanho, janela e vista
- [ ] Mesma quantidade de móveis; cor e desenho iguais
- [ ] Forno, fogão, fechaduras, tomadas, puxadores e pés de móveis iguais à original
- [ ] Verticais retas, recorte igual
- [ ] Luz da mesma direção, com cantos mais escuros; reflexos mantidos
- [ ] Madeira sem laranja, veios diferentes entre si, nitidez natural
- [ ] Defeito fixo do imóvel não foi escondido
- [ ] Objetos novos só os combinados, com sombra e tamanho reais
- [ ] Sem texto, flor ou pessoa

## O que foi reprovado e por quê
- **Tratamento por código:** "parece uma foto amadora".
- **Cozinha da rodada 7:** "aspecto de falso". Luz igual em tudo, reflexos apagados, janela de noite virando dia, madeira laranja, duas passagens na IA.

## Ferramenta e referências
- Gerador do ChatGPT pelo Codex, com o plano do usuário. Uma imagem por chamada.
- Referência visual neste repositório (quarto fictício): `docs/testes/2026-12-23-r6-1-areia.jpg` (simples) e
  `docs/testes/2026-12-23-r6-4b-livro.jpg` (completa).
- As fotos reais aprovadas são de terceiros e não ficam aqui. Local privado: **a definir pelo usuário**.
- O mesmo texto não gera imagem idêntica duas vezes. O padrão fixa o processo e o estilo; a conferência garante o resultado.
