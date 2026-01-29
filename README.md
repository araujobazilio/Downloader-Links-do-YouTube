# YouTube Links Downloader

Sistema web para extrair e filtrar links de vídeos de um canal do YouTube em massa.

## 🎯 Funcionalidades

- ✅ Extração automática de todos os vídeos de um canal
- ✅ Filtros por tipo (vídeos, shorts, todos)
- ✅ Busca por título
- ✅ Seleção individual ou em massa de vídeos
- ✅ Exportação em múltiplos formatos (TXT, JSON, CSV)
- ✅ Interface web moderna e responsiva
- ✅ Cache local para reutilização rápida

## 📋 Requisitos

- Python 3.8+
- pip (gerenciador de pacotes Python)

## 🚀 Instalação

### 1. Criar ambiente virtual (recomendado)

```bash
python -m venv venv
```

### 2. Ativar ambiente virtual

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

## 🎮 Como Usar

### 1. Iniciar o servidor

```bash
python app.py
```

Você verá uma mensagem como:
```
 * Running on http://127.0.0.1:5000
```

### 2. Abrir no navegador

Acesse: **http://127.0.0.1:5000**

### 3. Usar a interface

1. **Cole a URL do canal** no campo "URL do Canal"
   - Exemplo: `https://www.youtube.com/@crystalforged/`

2. **Clique em "Extrair Vídeos"**
   - O sistema começará a extrair todos os vídeos
   - Você verá o progresso em tempo real

3. **Filtre os vídeos** (opcional)
   - Por tipo: Vídeos, Shorts ou Todos
   - Por título: Digite para buscar

4. **Selecione os vídeos** que deseja
   - Clique nas caixas de seleção individuais
   - Ou use "Selecionar Tudo"

5. **Exporte os links**
   - TXT: Um link por linha (ideal para notebooks)
   - JSON: Com metadados completos
   - CSV: Para planilhas

## 📊 Formatos de Exportação

### TXT
Simples, um link por linha:
```
https://www.youtube.com/watch?v=...
https://www.youtube.com/watch?v=...
```

### JSON
Com metadados:
```json
[
  {
    "url": "https://www.youtube.com/watch?v=...",
    "title": "Título do vídeo",
    "type": "Vídeo",
    "duration": 600,
    "upload_date": "20240129"
  }
]
```

### CSV
Para planilhas:
```
URL,Título,Tipo,Duração (s)
"https://www.youtube.com/watch?v=...","Título","Vídeo",600
```

## 🔧 Funcionalidades Avançadas

### Cache
- Os vídeos extraídos são salvos em `videos_cache.json`
- Você pode reutilizar sem extrair novamente
- Use "Limpar Cache" para começar do zero

### Filtros
- **Tipo**: Separa vídeos de shorts automaticamente
- **Busca**: Filtra por palavras-chave no título
- Combine filtros para resultados mais precisos

## ⚠️ Notas Importantes

1. **Primeira extração pode demorar**: Depende da quantidade de vídeos
2. **Conexão com internet**: Necessária para extrair
3. **Limite de vídeos**: Funciona com canais com até 1000+ vídeos
4. **Shorts vs Vídeos**: Detectados automaticamente pela duração (≤60s = Short)

## 🐛 Troubleshooting

### "Erro ao extrair vídeos"
- Verifique se a URL do canal está correta
- Certifique-se de ter conexão com internet
- Tente novamente em alguns minutos

### "Nenhum vídeo encontrado"
- O canal pode estar vazio ou privado
- Verifique a URL do canal

### Porta 5000 já em uso
Mude a porta no final do `app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5001)  # Mude para 5001
```

## 📝 Estrutura do Projeto

```
Baixar Links Em Massa Youtube/
├── app.py                 # Backend Flask
├── requirements.txt       # Dependências
├── templates/
│   └── index.html        # Interface web
├── videos_cache.json     # Cache de vídeos (gerado)
└── README.md             # Este arquivo
```

## 🎓 Usando com Notebooks LLM

### Exemplo com Jupyter:

```python
import json

# Carregar links exportados
with open('youtube_links_20240129_143022.json', 'r') as f:
    videos = json.load(f)

# Usar como fontes
for video in videos:
    print(f"Vídeo: {video['title']}")
    print(f"Link: {video['url']}")
    # Processar com seu LLM aqui
```

## 📄 Licença

Livre para uso pessoal e educacional.

## 🤝 Suporte

Se encontrar problemas, verifique:
1. Python está instalado corretamente
2. Dependências foram instaladas (`pip install -r requirements.txt`)
3. Ambiente virtual está ativado
4. Porta 5000 está disponível
