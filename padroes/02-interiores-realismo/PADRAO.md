# Padrão 02 · Interiores com realismo

É o Padrão 01 em inglês americano mais os estudos de realismo. Pedido do usuário em 24/12/2026: "adicione os estudos de realismo no nosso método".
O Padrão 01 continua guardado e igual. Passo a passo, versões simples e completa e motivos de reprovação: `../01-interiores-natural/PADRAO.md`.

## O que muda
1. **Depois de listar os fixos, ler a luz e os materiais da foto** com `estudo-realismo.md` (45 critérios, texto do usuário). Usar só o que existe no cômodo.
2. **Escrever o campo `realismo`** do arquivo do cômodo, em inglês, nesta ordem:
   - *Source:* de onde vem a luz e como ela cai (critérios 1 a 5)
   - *Shadows:* sombra de contato de cada pé e base; frestas mais escuras, sem contorno preto (6 a 10)
   - *Reflections by material:* um a um, do mais polido ao mais fosco (11 a 15, 28, 31)
   - *Weight:* só com tecido, travesseiro ou manta (25, 35)
   - *Form:* elipses, quinas, espessura, prumo dos móveis (21 a 24)
   - *Surface:* veio e trama na escala certa; desgaste só onde a foto já mostra (26 a 30)
   - Cor rebatida, foco e grão (36, 41, 44)
3. **Fixos com quantidade exata** ("exactly two stools, never three") e detalhe do que a IA costuma trocar: azulejo, painéis da janela, pés de mesa, forno.
4. **Gerar sempre da foto original**, com `gerar.py` (mostra o pedido) no gerador indicado em `docs/geradores.md`.
5. **Conferir ampliado** com a lista do Padrão 01 e os critérios 7, 8, 12, 22, 25, 44 e 45.
6. **Erro:** não refazer. Mandar a imagem que saiu, dizendo qual é o defeito (ordem do usuário, 24/12/2026).

Ficam de fora em cômodo sem isso: vidro colorido, cáustica, líquido, condensação, vapor, movimento e névoa (16 a 20, 33, 34, 38 a 40).

## O que o teste mostrou
- Uma amostra por pedido, então são indícios. Ganho mais claro: a manta, com peso e dobras desiguais. Luz e reflexos mudaram pouco.
- `exemplos/cozinha-simples.json` é o texto exato da cozinha final. `quarto-simples.json` é o do quarto final, menos "and the wardrobe" na linha da câmera
  (o prumo do guarda-roupa já está em *Form*).
- **A melhorar:** o usuário achou a cozinha com bug, "tirando esse defeito", "um pouco melhor". Medido: a final ficou com madeira mais saturada e piso mais amarelo
  que a com bug, que estava mais perto da original no piso. Na correção também saiu do texto "interrupted at the joints", e o reflexo da lâmpada ficou liso demais.
  Testar a volta desse trecho e uma cor mais contida.
- Marca do forno com letras inventadas: o usuário mandou deixar.
- Faltam os textos `realismo` das versões completas e dos outros cômodos.
