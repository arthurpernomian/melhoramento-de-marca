# Estado do projeto (23/12/2026)

## Feito
- Repositório público `arthurpernomian/melhoramento-de-marca` e divisão PC / NUVEM.
- Ambiente próprio na nuvem, `melhoramento-de-marca`: mesma instalação e rede aberta do `Canal-Hist-rias-Stickerman`.
  A instalação automática só será provada quando uma sessão nova abrir nele.
- Não copiados: chaves do YouTube (são dos canais) e as do Drive por script (`GDRIVE_*`; o conector do Drive cobre o uso normal).
- PC preparado (tarefa 001). Falta conferir numa sessão aberta na pasta do projeto.
- Codex: plugin 1.0.6 e programa 0.180.0 instalados na máquina atual da nuvem, que é temporária.

## Em andamento
- Chaves da OpenAI e da ElevenLabs dão 401: são enviadas, mas no formato errado (diagnóstico de 23/12). Apagar as duas no
  ambiente e cadastrar de novo: OpenAI em `Authorization` com `Bearer`; ElevenLabs em `xi-api-key`, sem prefixo.
  Recadastradas em 23/12 e o erro continuou igual. Não trava o trabalho: os conectores da ElevenLabs (voz) e do OpenArt
  (imagem) respondem sem essas chaves.
- Automação do Instagram da empresa nova: proposta em `docs/instagram.md`.
- iFood responde 403 a acesso automático da nuvem. Cardápio: pedir prints ou o link aberto no navegador do PC.

## Pendências do usuário
- Criar a conta profissional do Instagram e conectá-la no Buffer.
- Login do Codex.
- Nome da empresa (o atual é provisório).
- Ok nas duas propostas do `CLAUDE.md`.
- Pasta do Drive para originais e finais.
- Depois da tarefa 001: pôr a pasta do projeto no Remote Control do app do Claude no PC.

## O PC (medido em 21/12/2026 pelo projeto Estudos)
Windows 11 Pro, i5-12400F, 32 GB de RAM, RTX 5060 Ti 16 GB, Blender 5.3.1, Python 3.12, ffmpeg 9.1, Drive em `G:`.
