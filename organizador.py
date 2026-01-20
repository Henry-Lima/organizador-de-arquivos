import os
from pathlib import Path
from unicodedata import name 


pasta_alvo = Path.home() / "Downloads"

categorias = {
    "Imagens": [".png", ".jpg", ".jpeg", ".gif"],
    
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx"],

    "Videos": [".mp4", ".avi", ".mkv"],

    "Musica": [".mp3", ".wav"],
}

pdr_categorias = ["Outra"] # caminho para todos que nãose encaixarem nas categorias


ext_categoria = {}
for categoria, exts in categorias.items():
    for ext in exts:
        ext_categoria[ext.lower()] = categoria


files = [f for f in pasta_alvo.iterdir() if f.is_file()]

for arquivo in files:
    ext = arquivo.suffix.lower()
    categoria = ext_categoria.get(ext, "Outra")
    alvo_dir = pasta_alvo / categoria
    alvo_dir.mkdir(exist_ok=True)
    arquivo.rename(alvo_dir / arquivo.name)

    print(f'Movido {arquivo.name} para {categoria}/')