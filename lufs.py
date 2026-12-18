import subprocess
import sys
import re
import os

def analisar_lufs(caminho):
    if not os.path.exists(caminho):
        print(f"Erro: ficheiro não encontrado -> {caminho}")
        return

    print(f"\nAnalisando: {os.path.basename(caminho)} ...")
    cmd = [
        "ffmpeg", "-i", caminho,
        "-af", "ebur128=peak=true",
        "-f", "null", "-"
    ]

    resultado = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    saida = resultado.stderr

    # Pega sempre a última ocorrência (do Summary final)
    lufs_i = re.findall(r"I:\s+([-\d.]+)\s+LUFS", saida)
    lra = re.findall(r"LRA:\s+([-\d.]+)\s+LU", saida)
    peak = re.findall(r"Peak:\s+([-\d.]+)\s+dBFS", saida)

    print("-" * 35)
    print(f"  Integrated (LUFS): {lufs_i[-1] if lufs_i else 'N/A'} LUFS")
    print(f"  True Peak:         {peak[-1] if peak else 'N/A'} dBFS")
    print(f"  LRA (Dinâmica):    {lra[-1] if lra else 'N/A'} LU")
    print("-" * 35 + "\n")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python lufs.py <caminho_do_audio>")
    else:
        analisar_lufs(sys.argv[1])
