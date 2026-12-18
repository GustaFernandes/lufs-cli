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

    lufs_val = lufs_i[-1] if lufs_i else None
    peak_val = peak[-1] if peak else None
    lra_val = lra[-1] if lra else None

    alerta = ""
    if peak_val is not None and float(peak_val) > -1.0:
        alerta = "  [!] Acima de -1.0 dBFS (risco de clipping em streaming)"

    print("-" * 45)
    print(f"  Arquivo:           {os.path.basename(caminho)}")
    print(f"  Integrated (LUFS): {lufs_val or 'N/A'} LUFS")
    print(f"  True Peak:         {peak_val or 'N/A'} dBFS{alerta}")
    print(f"  LRA (Dinâmica):    {lra_val or 'N/A'} LU")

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
        print(f"\nAnalisando {len(arquivos)} arquivo(s) em: {alvo}")
        for arq in arquivos:
            analisar_arquivo(arq)
    else:
        print("")
        analisar_arquivo(alvo)

    print("-" * 45 + "\n")

if __name__ == "__main__":
    main()
