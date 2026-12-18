import subprocess
import sys
import re
import os

EXTENSOES = (".wav", ".mp3", ".flac", ".m4a", ".ogg")

def analisar_arquivo(caminho):
    cmd = [
        "ffmpeg", "-i", caminho,
        "-af", "ebur128=peak=true",
        "-f", "null", "-"
    ]

    resultado = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    saida = resultado.stderr

    lufs_i = re.findall(r"I:\s+([-\d.]+)\s+LUFS", saida)
    lra = re.findall(r"LRA:\s+([-\d.]+)\s+LU", saida)
    peak = re.findall(r"Peak:\s+([-\d.]+)\s+dBFS", saida)

    lufs_val = lufs_i[-1] if lufs_i else "N/A"
    peak_val = peak[-1] if peak else "N/A"
    lra_val = lra[-1] if lra else "N/A"

    status = "OK"
    if peak_val != "N/A" and float(peak_val) > -1.0:
        status = "!CLIP"

    return {
        "nome": os.path.basename(caminho),
        "lufs": lufs_val,
        "peak": peak_val,
        "lra": lra_val,
        "status": status
    }

def truncar(texto, limite=22):
    return texto if len(texto) <= limite else texto[:limite - 3] + "..."

def imprimir_tabela(resultados):
    linha = "-" * 54
    print(f"\n{linha}")
    print(f"{'ARQUIVO':<22} {'LUFS':>6} {'PEAK':>6} {'LRA':>5} {'ST':>6}")
    print(linha)
    for r in resultados:
        print(f"{truncar(r['nome']):<22} {r['lufs']:>6} {r['peak']:>6} {r['lra']:>5} {r['status']:>6}")
    print(f"{linha}\n")

def main():
    if len(sys.argv) < 2:
        print("Uso: python lufs.py <arquivo_ou_pasta>")
        return

    alvo = sys.argv[1]
    if not os.path.exists(alvo):
        print(f"Erro: caminho não encontrado -> {alvo}")
        return

    if os.path.isdir(alvo):
        arquivos = sorted(
            os.path.join(alvo, f)
            for f in os.listdir(alvo)
            if f.lower().endswith(EXTENSOES)
        )
        if not arquivos:
            print("Nenhum arquivo de áudio encontrado na pasta.")
            return
        print(f"Analisando {len(arquivos)} arquivo(s)...")
        resultados = [analisar_arquivo(arq) for arq in arquivos]
    else:
        print(f"Analisando {os.path.basename(alvo)}...")
        resultados = [analisar_arquivo(alvo)]

    imprimir_tabela(resultados)

if __name__ == "__main__":
    main()
