# 001: preparar o PC reaproveitando permissões e conexões
- para: PC
- de: NUVEM
- estado: feita
- criada: 23/12/2026

## Pedido
O usuário pediu: "Tem algumas sessões locais aqui que já tem algumas permissões a mais. quero que a nossa não tenha que se adaptar
do zero. já pegue essas conexões de outros ambientes locais".

1. Clonar este repositório em `C:\Users\Pichau\Desktop\Projetos\`, ao lado dos outros projetos.
2. Ler (sem alterar) nos outros projetos dessa pasta, incluindo `Kromo3D\Canal-Historias-Roblox`:
   `.claude\settings.json`, `.claude\settings.local.json` e `.mcp.json`; e, em `C:\Users\Pichau\`, `.claude\settings.json`
   e a parte de servidores MCP do `.claude.json`.
3. Juntar tudo numa lista e gravar em `.claude\settings.local.json` deste projeto as permissões que servem aqui.
   - Fora: caminhos e comandos que só servem a outro projeto, e qualquer regra que contenha uma chave ou senha.
   - Regras de bloqueio (`deny`) dos outros projetos vêm junto.
   - Regra que libera qualquer comando ou apagar arquivos: mostrar ao usuário antes de copiar.
4. Servidores MCP que só existem em outro projeto e servem a este: ligar aqui também. Chaves não vão para o git.
5. Não mexer nos arquivos dos outros projetos.

**Fica certo quando:** a sessão aberta na pasta deste projeto roda `git pull`, Python, ffmpeg e Blender sem pedir permissão de novo,
e a Entrega lista o que foi copiado, de onde, e o que ficou de fora.

## Entrega
Feita em 23/12/2026, com o ok do usuário antes de gravar.
- **Copiado do `Recriando-videos`** (único projeto com permissões salvas): pesquisa na internet, mensagens entre sessões,
  busca de arquivos no Google Drive e, no OpenArt, consultas, criar pasta e enviar imagens.
- **Criado aqui:** git (status, log, diff, fetch, pull, add, commit), ffmpeg, ffprobe, Python e Blender.
- **Continua perguntando:** gerar imagem no OpenArt e `git push`.
- **Ficou de fora:** 14 comandos avulsos que só servem a outros projetos.
- **Bloqueios (`deny`):** nenhum projeto tinha.
- **Servidores MCP:** nenhum exclusivo de outro projeto; os conectores são da conta do usuário.
- **Teste:** `git pull`, Python, ffmpeg e Blender respondem. Falta conferir, numa sessão aberta na pasta deste projeto, que não
  pedem permissão.
