"""Prepara um vídeo longo (show, palestra) para tocar no painel como UM vídeo só, em pedaços.

O artefato aceita no máximo 32 MiB por arquivo; um show de 1 hora não cabe. Aqui o vídeo vira
um MP4 fragmentado: um arquivo de início (init.mp4) e pedaços de ~3 minutos (.m4s). A página
junta os pedaços por trás (MediaSource) e mostra uma linha do tempo única, sem partes visíveis.

Uso: python preparar_continuo.py VIDEO.mp4 PASTA_SAIDA [--altura 540] [--pedaco 180]
Gera em PASTA_SAIDA: init.mp4, p000.m4s, p001.m4s ... e continuo.json (modelo do campo "continuo").

Depois:
1. upload_asset com init.mp4 e todos os .m4s (até 25 arquivos e 64 MiB por chamada; repetir).
2. Trocar em continuo.json cada nome de arquivo pela url que o upload_asset devolveu.
3. Pôr o objeto no item do videos.json: {"id", "titulo", "arquivo": "<id>/indice.json", "continuo": {...}}.
   (o campo "arquivo" só precisa ser único: a página usa o "continuo").
"""
import argparse, json, os, subprocess, glob

ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("saida")
ap.add_argument("--altura", type=int, default=540, help="altura da cópia leve (padrão 540)")
ap.add_argument("--pedaco", type=float, default=180, help="segundos por pedaço (padrão 180)")
ap.add_argument("--crf", type=int, default=28)
a = ap.parse_args()
os.makedirs(a.saida, exist_ok=True)
for f in glob.glob(os.path.join(a.saida, "p*.m4s")) + glob.glob(os.path.join(a.saida, "init.mp4")):
    os.remove(f)

# H.264 High 3.1 + AAC: toca em qualquer navegador, inclusive iPhone (ManagedMediaSource).
subprocess.run([
    "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", os.path.abspath(a.video),
    "-vf", f"scale=-2:{a.altura},fps=30,format=yuv420p",
    "-c:v", "libx264", "-profile:v", "high", "-level:v", "3.1", "-crf", str(a.crf), "-preset", "veryfast",
    "-g", "60", "-keyint_min", "60", "-sc_threshold", "0",
    "-force_key_frames", f"expr:gte(t,n_forced*{a.pedaco})",
    "-c:a", "aac", "-b:a", "128k", "-ac", "2", "-ar", "48000",
    "-f", "hls", "-hls_time", str(a.pedaco), "-hls_playlist_type", "vod",
    "-hls_segment_type", "fmp4", "-hls_fmp4_init_filename", "init.mp4",
    "-hls_segment_filename", "p%03d.m4s", "lista.m3u8"], check=True, cwd=a.saida)

# Tempos de cada pedaço, lidos da lista HLS.
pedacos, t = [], 0.0
for linha in open(os.path.join(a.saida, "lista.m3u8"), encoding="utf-8"):
    linha = linha.strip()
    if linha.startswith("#EXTINF:"):
        d = float(linha[8:].split(",")[0])
    elif linha.endswith(".m4s"):
        pedacos.append({"url": linha, "t0": round(t, 3), "t1": round(t + d, 3)}); t += d
grandes = [p["url"] for p in pedacos if os.path.getsize(os.path.join(a.saida, p["url"])) > 32 * 2**20]
modelo = {"mime": 'video/mp4; codecs="avc1.64001f, mp4a.40.2"', "duracao": round(t, 3), "init": "init.mp4", "pedacos": pedacos}
json.dump(modelo, open(os.path.join(a.saida, "continuo.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{len(pedacos)} pedaços, {t/60:.1f} min. Modelo em continuo.json")
if grandes:
    print("ATENÇÃO: pedaços acima de 32 MiB (diminua --pedaco ou --altura, ou aumente --crf):", grandes)
