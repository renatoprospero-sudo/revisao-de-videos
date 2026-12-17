# Revisão de vídeos: skill para o Claude

Painel de revisão e aprovação de vídeos, parecido com Frame.io, que roda como **artefato do Claude**.
O cliente ou o editor-chefe assiste no celular, pausa, marca o que mudar no segundo exato e clica em
**Enviar alterações** ou **Aprovar**. O Claude recebe tudo numa mensagem e faz a próxima versão.

## O que tem

- Player com régua de arrastar, ajuste quadro a quadro, pular por take e velocidade 0,25x a 2x.
- No computador, é só digitar: o vídeo pausa e o texto já entra no comentário.
- Comentários com tempo e take, botões rápidos (Trocar take, Encurtar, Música, "Gostei, não mexer"...).
- Lista "O que mudou nesta versão" com o pedido e o que foi feito.
- Situação da versão e aviso direto ao Claude na conversa.
- Vídeo longo (show) tocado como um só, em pedaços, com link opcional do YouTube.
- Programa que mantém só a última versão de cada vídeo e sempre deixa espaço para mais um.

## Instalar

Copie a pasta `revisao-de-videos` para `~/.claude/skills/` (Claude Code) ou envie o zip como skill no claude.ai.
Precisa do servidor de artefatos do Claude (ferramentas `publish_files`, `declare_capabilities`, `db_query`...),
de Python 3 e de ffmpeg.

Depois é só pedir: "cria o painel de revisão de vídeos" ou "manda a v2 para o painel".

## Licença

MIT
