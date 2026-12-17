---
name: revisao-de-videos
description: Painel "Revisão de vídeos" (artefato do Claude, parecido com Frame.io) para mandar versões de vídeo ao cliente ou editor-chefe, receber comentários no segundo exato e a aprovação. Use para criar o painel, publicar uma versão nova nele, ler e atender os comentários, tratar "Enviar alterações" e "Aprovar", publicar vídeo longo (show) sem partes, ou acompanhar o painel enquanto a pessoa revisa.
---

# Revisão de vídeos

Painel de revisão e aprovação de vídeos feito como artefato do Claude. A pessoa assiste no celular ou no computador, pausa, marca o que mudar naquele segundo e envia. O Claude recebe tudo junto e faz a próxima versão.

## O que o painel faz

- **Player vertical (9:16)** grande. Vídeo de show ou palestra aparece em 16:9.
- **Régua de arrastar:** o vídeo roda junto com o dedo, com um balão que mostra o tempo.
- **Ajuste fino:** roda de quadro a quadro, botões ‹ › e velocidade 1x, 0,5x, 0,25x e 2x.
- **Comentário no tempo exato:** ao pausar, o tempo fica marcado sozinho, e tocar na caixa de texto também pausa. Botões rápidos: Trocar take, Encurtar, Começar depois, Transição, Música e "Gostei, não mexer". Escrever é opcional. Há ainda a opção "Vale para o vídeo todo" e os botões −0,5 s e +0,5 s.
- **Marcas na régua:** coral para pedido, verde para "gostei", cinza para feito. Riscos finos mostram os cortes entre takes.
- **Nome do take atual** embaixo do vídeo. Cada comentário guarda em qual take foi feito.
- **Pular por take:** botões "⏮ Take" e "Take ⏭" ao lado do −2s e do +2s. Cada toque pausa no começo do take anterior ou do seguinte, já marcando o comentário ali. Só aparecem quando o vídeo tem `takes`.
- **"O que mudou nesta versão":** lista o que foi pedido e o que foi feito, com botão para ir ao ponto.
- **Lista de comentários** com Feito/Reabrir e Apagar (pede confirmação).
- **Situação da versão** (Em revisão, Alterações pedidas, Aprovado) e dois botões:
  - **Enviar alterações:** manda ao Claude, numa mensagem só, todos os comentários abertos, com tempo e take, e também os "não mexer".
  - **Aprovar e finalizar:** avisa o Claude que pode entregar em alta.
- **Vídeo longo sem partes visíveis:** os pedaços entram por trás e a linha do tempo é uma só. Embaixo do vídeo pode ir um link do YouTube em alta.
- **No computador, é só digitar:** qualquer letra, número ou sinal pausa o vídeo e já entra na caixa de comentário.
- **Atalhos no computador:** espaço toca e pausa, as setas andam um quadro, Shift+setas andam 1 segundo e Ctrl+Enter salva.
- **Controles antes do play:** os botões funcionam mesmo antes de a pessoa dar play no vídeo. No iPhone, o primeiro toque já pede o carregamento; enquanto o vídeo abre, aparece "Carregando o vídeo…" e os toques são guardados e somados.
- O vídeo é guardado na memória do navegador, para o arrasto não depender da internet.
- Tema claro ou escuro, conforme o aparelho.

## Arquivos desta skill

- `assets/index.html`: a página completa.
- `assets/videos.exemplo.json`: modelo da lista de vídeos.
- `scripts/adicionar_versao.py`: acrescenta uma versão, copia a prévia e limpa o painel.
- `scripts/preparar_continuo.py`: prepara vídeo longo em pedaços.
- `references/formato.md`: campos do `videos.json` e do banco de dados.
- `references/acompanhar.md`: como ficar de olho no painel enquanto a pessoa revisa (opcional).

## Regras de uso

1. **Um painel só.** Antes de criar, procure com `list_artifacts` (query "Revisão de vídeos"). Se já existir, use esse sempre, sem criar outro. Guarde o slug numa memória.
2. **Só a última versão de cada vídeo** fica no painel, e sempre sobra espaço para mais um. O `adicionar_versao.py` faz essa conta.
3. **Nada é apagado do computador.** Do painel saem só as cópias antigas.
4. **O que não foi comentado não muda.** Atenda todos os comentários abertos de uma vez. Se notar outro problema, avise e pergunte, sem mexer.
5. Cada versão nova leva o campo `mudancas`: o que foi pedido e o que foi feito.

## Criar o painel (uma vez)

1. Crie uma pasta local para o painel (ex.: `revisao/`) com `index.html` (copiado de `assets/`), `videos.json` (`[]`) e a pasta `videos/`.
2. Publique com `publish_files`, título "Revisão de vídeos" e ícone "video": envie `index.html` e `videos.json`.
3. Declare as capacidades com `read_declaration` e depois `declare_capabilities`:
   ```json
   {"db": {"rules": [{"path": "", "read": "view", "write": "interact"}]}, "comments": {}, "assets": {}}
   ```
   - `db` guarda os comentários e a situação de cada versão.
   - `comments` permite que os botões avisem o Claude na conversa.
   - `assets` é usado no vídeo longo.
4. Mande o link à pessoa e anote o slug.

## Publicar uma versão

1. Gere a **prévia** para o painel: MP4 H.264 com `+faststart` e no máximo 32 MiB. Para vertical: 720x1280, crf 26, AAC 128k.
2. Rode:
   ```
   python scripts/adicionar_versao.py PASTA nome-v2 "Nome do vídeo · v2" previa.mp4 "caminho do arquivo final em alta"
   ```
   O id termina em `-vN`, `-corteN` ou `-amostraN`; é por esse final que o programa sabe que `nome-v2` substitui `nome-v1`.
3. No item novo do `videos.json`, acrescente se tiver:
   - `takes`: `[{"t": 0, "nome": "chegada"}, ...]`, o início de cada take em segundos. Sempre objetos com `t` e `nome`, nunca listas como `[0, "chegada"]`;
   - `mudancas`: `[{"t": 3.3, "pedido": "...", "feito": "..."}]`;
   - `youtube`: link do vídeo em alta.
4. Antes de publicar, chame `list_files` no painel. Depois publique com `publish_files`:
   - `files`: `videos.json` e `videos/<id>.mp4`;
   - `remove`: a lista que o programa imprimiu.

   Com `base_version` da última leitura. Se o artefato estiver compartilhado, passe `shared_live`.
5. A página abre sempre na versão mais nova. Mande o link com `#id` no fim, para abrir direto nela.

## Vídeo longo (show, palestra)

O artefato aceita até 32 MiB por arquivo. Para um show:
1. `python scripts/preparar_continuo.py show.mp4 pasta_pedacos`. O vídeo vira uma cópia leve de 540p, em pedaços de 3 min.
2. Use `upload_asset` com `init.mp4` e todos os `.m4s` (até 25 arquivos e 64 MiB por chamada; repita se precisar).
3. Em `continuo.json`, troque cada nome de arquivo pela `url` devolvida.
4. No `videos.json`: `{"id", "titulo", "arquivo": "<id>/indice.json", "continuo": {...}, "youtube": "..."}`.
   O campo `arquivo` só precisa ser único.
5. Publique só o `videos.json`. Se o navegador não tocar, a página manda a pessoa ao link do YouTube.

## Quando a pessoa clica nos botões

A página manda uma mensagem na conversa que começa com `[Revisão de vídeos]`.

- **ALTERAÇÕES PEDIDAS:** a mensagem traz cada comentário com tempo, take e tipo, e a lista "NÃO MEXER".
  1. Confirme no banco: `db_query` na coleção `comentarios` com `video == <id>` e `feito == false`.
  2. Faça a próxima versão e publique como acima, com `mudancas` preenchido.
  3. Marque os comentários atendidos: `db_write` com `feito: true`.
- **APROVADO:** entregue o arquivo final em alta (o campo `final` do item) pelo caminho que a pessoa usa.

Se a pessoa disser só "pode seguir" na conversa, leia os comentários abertos pelo banco.

## Erros comuns

- Publicar sem `list_files` antes, ou com `base_version` velho: dá conflito. Leia de novo e repita.
- Prévia acima de 32 MiB: o envio falha. Baixe o crf ou a resolução.
- Esquecer o `remove`: o painel enche e o próximo vídeo não cabe.
- Mudar o `id` de uma versão já comentada: os comentários ficam ligados ao id antigo.
