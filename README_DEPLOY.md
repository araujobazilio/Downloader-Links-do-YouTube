# 🚀 Deploy no Render - Guia Passo a Passo

Este guia mostra como fazer deploy da aplicação YouTube Links Downloader no Render gratuitamente.

## 📋 Pré-requisitos

1. Conta no GitHub (gratuita)
2. Conta no Render (gratuita)
3. Git instalado no seu computador

---

## 🔧 Passo 1: Preparar o Repositório Git

### 1.1 Inicializar Git (se ainda não fez)

Abra o terminal na pasta do projeto e execute:

```bash
git init
git add .
git commit -m "Initial commit - YouTube Links Downloader"
```

### 1.2 Criar Repositório no GitHub

1. Acesse: https://github.com/new
2. Nome do repositório: `youtube-links-downloader`
3. Deixe como **Público** (necessário para plano gratuito do Render)
4. **NÃO** marque "Add a README file"
5. Clique em **"Create repository"**

### 1.3 Conectar e Enviar para GitHub

Copie os comandos que o GitHub mostra e execute no terminal:

```bash
git remote add origin https://github.com/SEU_USUARIO/youtube-links-downloader.git
git branch -M main
git push -u origin main
```

**Substitua `SEU_USUARIO` pelo seu nome de usuário do GitHub!**

---

## 🌐 Passo 2: Deploy no Render

### 2.1 Criar Conta no Render

1. Acesse: https://render.com
2. Clique em **"Get Started"**
3. Faça login com sua conta do GitHub

### 2.2 Criar Novo Web Service

1. No dashboard do Render, clique em **"New +"**
2. Selecione **"Web Service"**
3. Conecte seu repositório GitHub:
   - Clique em **"Connect a repository"**
   - Autorize o Render a acessar seus repositórios
   - Selecione `youtube-links-downloader`

### 2.3 Configurar o Web Service

Preencha os campos:

- **Name**: `youtube-links-downloader` (ou qualquer nome)
- **Region**: Escolha o mais próximo (ex: Oregon - US West)
- **Branch**: `main`
- **Root Directory**: (deixe em branco)
- **Runtime**: `Python 3`
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `gunicorn app:app`

### 2.4 Plano Gratuito

- Selecione **"Free"** (plano gratuito)
- ⚠️ **Importante**: O app pode "dormir" após 15 minutos de inatividade

### 2.5 Variáveis de Ambiente (Opcional)

Se quiser, adicione em **"Environment Variables"**:

- `PYTHON_VERSION`: `3.11.0`

### 2.6 Criar Web Service

1. Clique em **"Create Web Service"**
2. Aguarde o deploy (pode levar 5-10 minutos)
3. Você verá os logs em tempo real

---

## ✅ Passo 3: Acessar Aplicação

Quando o deploy terminar:

1. O Render mostrará a URL da sua aplicação
2. Formato: `https://youtube-links-downloader-XXXX.onrender.com`
3. Clique na URL para acessar!

---

## 🔄 Atualizações Futuras

Sempre que você fizer alterações:

```bash
git add .
git commit -m "Descrição da alteração"
git push
```

O Render fará deploy automático! 🎉

---

## ⚠️ Limitações do Plano Gratuito

- **Inatividade**: App "dorme" após 15 min sem uso
- **Primeiro acesso**: Pode demorar 30-60s para "acordar"
- **Horas mensais**: 750 horas/mês (suficiente para uso pessoal)

---

## 🆘 Problemas Comuns

### Deploy falhou

1. Verifique os logs no Render
2. Certifique-se que `requirements.txt` está correto
3. Verifique se `Procfile` existe

### App não carrega

1. Aguarde 30-60s (pode estar "acordando")
2. Verifique logs no Render
3. Teste localmente primeiro: `python app.py`

### Erro de porta

- O Render define a porta automaticamente
- Não precisa configurar nada extra

---

## 💡 Alternativas ao Render

Se preferir outro serviço:

### Railway
1. Acesse: https://railway.app
2. Conecte GitHub
3. Deploy automático (similar ao Render)

### PythonAnywhere
1. Acesse: https://www.pythonanywhere.com
2. Upload manual dos arquivos
3. Configuração via painel web

---

## 📞 Suporte

Se tiver problemas:

1. Verifique os logs no Render
2. Teste localmente primeiro
3. Confira se todos os arquivos foram enviados ao GitHub

---

## 🎯 Checklist Final

- [ ] Repositório criado no GitHub
- [ ] Código enviado para GitHub (`git push`)
- [ ] Conta criada no Render
- [ ] Web Service criado e conectado ao GitHub
- [ ] Deploy concluído com sucesso
- [ ] Aplicação acessível via URL do Render

**Pronto! Sua aplicação está online! 🚀**
