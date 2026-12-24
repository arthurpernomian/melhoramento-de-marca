# Padrões aprovados

| Nº | Nome | Para quê | Aprovado em | Commit de recuperação |
|---|---|---|---|---|
| 01 | Interiores natural | Fotos de imóvel para anúncio | 24/12/2026 | `5d6bedb91f29` |
| 01 (inglês) | Interiores natural | O mesmo, com o pedido em inglês americano | tradução pedida em 24/12/2026 | ver `LEIA.md` da pasta |
| 02 | Interiores realismo (**em uso**) | O 01 em inglês com os estudos de realismo | entrou no método em 24/12/2026 | ver `git log` da pasta |

## Regras para não perder a identidade
1. **Padrão aprovado não se edita.** Mudança pedida pelo usuário vira pasta nova (02, 03...), com a data e as palavras dele.
2. **Só o usuário aprova um padrão.** Teste fica em `docs/`; só vem para cá depois do ok.
3. **Antes de usar**, rodar `sha256sum -c TRAVA.sha256` na pasta do padrão. Se falhar, recuperar com `git checkout <commit da tabela> -- padroes/<pasta>`.
4. **Antes de entregar**, comparar com as imagens de referência do padrão e passar a lista de conferência.
5. **Cada padrão guarda:** passo a passo, texto exato, exemplos, imagens de referência, o que foi reprovado e por quê.
6. **Se o gerador mudar** e o resultado sair diferente, refazer um exemplo conhecido e comparar antes de atender cliente.
