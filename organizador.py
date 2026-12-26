import sys, shutil
from pathlib import Path
CATEGORIAS = {".jpg":"imagens",".png":"imagens",".pdf":"documentos",".docx":"documentos",
              ".mp4":"videos",".mp3":"audios",".zip":"compactados",".py":"codigos"}
def organizar(pasta):
    pasta = Path(pasta); movidos = 0
    for arq in pasta.iterdir():
        if arq.is_file() and arq.suffix.lower() in CATEGORIAS:
            destino = pasta / CATEGORIAS[arq.suffix.lower()]; destino.mkdir(exist_ok=True)
            shutil.move(str(arq), destino / arq.name); movidos += 1
    print(f"{movidos} arquivo(s) organizado(s) em {pasta}")
if __name__ == "__main__":
    organizar(sys.argv[1] if len(sys.argv) > 1 else ".")
