# 📁 Organizador de Arquivos

Script Python que organiza automaticamente os arquivos da pasta Downloads em categorias baseadas em suas extensões.

## 🎯 Funcionalidades

- Organiza arquivos automaticamente por tipo
- Cria pastas de categorias automaticamente
- Move arquivos para suas respectivas pastas
- Categorias suportadas:
  - **Imagens**: PNG, JPG, JPEG, GIF
  - **Documentos**: PDF, DOCX, TXT, XLSX
  - **Vídeos**: MP4, AVI, MKV
  - **Música**: MP3, WAV
  - **Outra**: Qualquer outro tipo de arquivo

## 📋 Requisitos

- Python 3.6 ou superior
- Bibliotecas padrão do Python (não requer instalação de pacotes externos)

## 🚀 Como Usar

1. Clone ou baixe este repositório
2. Execute o script:

```bash
python organizador.py
```

O script irá:
- Escanear a pasta Downloads do usuário
- Criar as pastas de categorias (se não existirem)
- Mover os arquivos para suas respectivas pastas
- Exibir mensagens de confirmação para cada arquivo movido

## ⚙️ Configuração

Você pode personalizar o script editando as seguintes variáveis em `organizador.py`:

### Alterar pasta de destino

```python
pasta_alvo = Path.home() / "Downloads"  # Altere para a pasta desejada
```

### Adicionar/remover categorias e extensões

```python
categorias = {
    "Imagens": [".png", ".jpg", ".jpeg", ".gif"],
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "Musica": [".mp3", ".wav"],
}
```

### Alterar nome da pasta para arquivos não categorizados

```python
pdr_categorias = ["Outra"]  # Altere para o nome desejado
```

## 📝 Notas

- O script move os arquivos (não copia), então certifique-se de ter um backup se necessário
- Arquivos já organizados não serão movidos novamente
- O script é case-insensitive para extensões de arquivo
- A pasta "Outra" será criada automaticamente para arquivos que não se encaixam em nenhuma categoria

## ⚠️ Aviso

Este script move arquivos permanentemente. Use com cuidado e certifique-se de entender o que o script faz antes de executá-lo.

## 📄 Licença

Este projeto é de código aberto e está disponível para uso livre.
