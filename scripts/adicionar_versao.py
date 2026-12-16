"""Acrescenta uma versão no fim de videos.json (a página abre na última), copia a prévia e limpa o painel.

Uso:
  python adicionar_versao.py PASTA ID "Título" "previa.mp4" ["caminho do arquivo final em alta"]
  python adicionar_versao.py PASTA --limpar        (só limpa, sem acrescentar)

PASTA é a cópia local do painel (index.html, videos.json e videos/).
Depois: publicar com publish_files (videos.json + videos/ID.mp4) e passar em `remove`
a lista que o programa imprimir.

Regras:
- No painel fica só a última versão de cada vídeo ("x-v2" substitui "x-v1").
- Sempre sobra espaço para mais um vídeo (limite de 256 MiB por versão do artefato).
- Se ainda faltar espaço, saem os vídeos mais antigos (o programa avisa).
- Nada é apagado do computador.
"""
import json, sys, shutil, os, re

LIMITE, RESERVA = 256 * 2**20, 35 * 2**20   # reserva = uma prévia do tamanho máximo, com folga


def grupo(i):  # "festa-v3", "historia-v2-r", "promo-corte5" -> nome do vídeo sem a versão
    return re.sub(r"-(v|corte|amostra)\d+(-r)?$", "", i)


def tamanho(raiz, x):
    p = os.path.join(raiz, "videos", x["arquivo"])
    if os.path.exists(p):
        x["bytes"] = os.path.getsize(p)
    if not x.get("bytes"):
        sys.exit(f"Sem o tamanho de {x['id']}: ver em list_files e anotar em 'bytes' no videos.json")
    return x["bytes"]


def limpar(raiz, lista):
    ultima = {grupo(x["id"]): x["id"] for x in lista}
    fica = [x for x in lista if ultima[grupo(x["id"])] == x["id"]]
    while len(fica) > 1 and sum(tamanho(raiz, x) for x in fica) > LIMITE - RESERVA:
        print("ATENÇÃO, sai por falta de espaço (avisar a pessoa):", fica[0]["id"])
        fica.pop(0)
    return fica


if __name__ == "__main__":
    raiz = os.path.abspath(sys.argv[1]); args = sys.argv[2:]
    lista_p = os.path.join(raiz, "videos.json")
    os.makedirs(os.path.join(raiz, "videos"), exist_ok=True)
    lista = json.load(open(lista_p, encoding="utf-8-sig")) if os.path.exists(lista_p) else []
    antes = {x["arquivo"] for x in lista}
    if args[0] != "--limpar":
        vid, titulo, previa = args[:3]
        shutil.copyfile(previa, os.path.join(raiz, "videos", vid + ".mp4"))
        item = {"id": vid, "titulo": titulo, "arquivo": vid + ".mp4"}
        if len(args) > 3:
            item["final"] = args[3]
        lista = [x for x in lista if x["id"] != vid] + [item]
    lista = limpar(raiz, lista)
    tam = sum(tamanho(raiz, x) for x in lista)
    json.dump(lista, open(lista_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(lista)} vídeos no painel, {tam/2**20:.0f} de 256 MB; sobram {(LIMITE-tam)/2**20:.0f} MB")
    print("remove:", json.dumps(["videos/" + a for a in sorted(antes - {x["arquivo"] for x in lista})]))
