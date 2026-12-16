# Formato dos dados

## videos.json (lista, a mais nova por último)

| campo | obrigatório | o que é |
|---|---|---|
| `id` | sim | único; termina em `-vN`, `-corteN` ou `-amostraN` (pode ter `-r` no fim) |
| `titulo` | sim | aparece na lista de escolha |
| `arquivo` | sim | nome do arquivo em `videos/` (ou um nome único quando usa `continuo`) |
| `final` | não | caminho do arquivo em alta no computador, para entregar quando aprovado |
| `takes` | não | `[{"t": segundos, "nome": "..."}]`: início de cada take (riscos na régua e nome do take) |
| `mudancas` | não | `[{"t", "pedido", "feito"}]`: aparece em "O que mudou nesta versão" |
| `youtube` | não | link `https://` mostrado embaixo do vídeo |
| `continuo` | não | vídeo longo em pedaços: `{mime, duracao, init, pedacos:[{url,t0,t1}]}` |
| `bytes` | não | tamanho da prévia, quando ela não está na pasta local (o programa usa para a conta de espaço) |

## Banco de dados do artefato

- `comentarios/<id automático>`: `{video, t, texto, tipo, geral, take, criado, feito}`.
  `tipo` é um de `trocar`, `encurtar`, `comecar`, `transicao`, `musica`, `gostei` ou vazio.
- `aprovacoes/<id do vídeo>`: `{status: "aprovado" | "alteracoes", quando: milissegundos}`.

Ler: `db_query` (coleção `comentarios`, filtro `video == id`, `feito == false`) e `db_get aprovacoes/<id>`.
Marcar como feito: `db_write` no `comentarios/<id>` com `feito: true`.
