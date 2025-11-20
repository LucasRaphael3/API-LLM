# 🤖 Tradutor de Erros Técnicos (EL15)

Este projeto utiliza a API do **Google Gemini** para "traduzir" mensagens de erro complexas de programação para uma linguagem simples e didática, utilizando analogias.

## 🚀 Tecnologias Utilizadas
- Python 3
- Google Generative AI
- Python Dotenv (para segurança de variáveis)

## 📦 Como instalar e rodar

### 1. Clone o repositório
git clone https://github.com/SEU_USUARIO/nome-do-projeto.git
cd nome-do-projeto

### 2. Instale as dependências
pip install -r requirements.txt

### 3. Configure as credenciais
Crie um arquivo `.env` na raiz do projeto (baseado no arquivo `.env.example`) e adicione sua chave da API:
GEMINI_API_KEY=sua_chave_secreta_aqui

### 4. Execute o projeto
python main.py