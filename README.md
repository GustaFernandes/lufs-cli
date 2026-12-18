# lufs-cli

Utilitário de linha de comando leve em Python para medir **Integrated LUFS**, **True Peak** e **LRA (Loudness Range)** de arquivos de áudio usando o filtro `ebur128` do FFmpeg.

Projetado para ser simples, sem dependências Python externas, e funcionar perfeitamente no **Termux (Android)** ou em qualquer terminal.

## Recursos

- Medição de **Integrated LUFS**, **True Peak (dBFS)** e **LRA (LU)** via FFmpeg (`ebur128`).
- Suporte a **arquivo único** ou **análise em lote de pastas**.
- Formatos aceitos: `.wav`, `.mp3`, `.flac`, `.m4a`, `.ogg`.
- **Saída em tabela compacta** (otimizada para telas de celular).
- Alerta `!CLIP` quando o *True Peak* ultrapassa `-1.0 dBFS`.

## Requisitos

- Python 3
- FFmpeg

### Instalação no Termux (Android)

    pkg install ffmpeg python -y
    termux-setup-storage

## Como usar

Clone o repositório e entre na pasta:

    git clone git@github.com:GustaFernandes/lufs-cli.git
    cd lufs-cli

Analisar um arquivo único:

    python lufs.py ~/storage/downloads/"musica.wav"

Analisar uma pasta inteira:

    python lufs.py ~/storage/downloads/

### Exemplo de saída

    ------------------------------------------------------
    ARQUIVO                  LUFS   PEAK   LRA     ST
    ------------------------------------------------------
    minha_faixa_master.wav   -7.4    0.0   8.8  !CLIP
    ------------------------------------------------------

## Licença

MIT
