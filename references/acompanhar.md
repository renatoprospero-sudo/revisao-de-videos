# Acompanhar o painel enquanto a pessoa revisa (opcional)

Normalmente não é preciso: os botões "Enviar alterações" e "Aprovar" já mandam mensagem na conversa.
Use só se a pessoa pedir para você ficar de olho, ou se a página não conseguir avisar (sem conversa aberta).
Crie as tarefas só com o pedido dela.

Guarde em `pendentes.json` os ids aguardando aprovação e em `atendidos.json` o último `quando` tratado de cada id.

**Fase 1, espera (a cada 5 min):** para cada id pendente, `db_get aprovacoes/<id>`.
- Se `aprovado` e `quando` for novo: entregar o final e tirar o id da lista.
- Se houver comentário em aberto: trocar para a Fase 2 e dizer em uma linha que viu o comentário.
- Se nada mudou: encerrar em silêncio.

**Fase 2, atento (a cada 1 min):** se `alteracoes` com `quando` novo, gravar o `quando`, ler os comentários abertos, fazer a próxima versão, publicar, marcar como feitos e voltar para a Fase 1. Se `aprovado`, entregar.
Quando `pendentes.json` ficar vazia, apagar as tarefas.
