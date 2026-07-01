# Guia de Execução - Portfólio e Microserviço de Notificações

Este guia detalha o passo a passo para clonar, configurar e executar o projeto principal (Portfólio) e o Microserviço de Notificações.

## 1. Microserviço de Notificação (Porta 8001)

Abra o terminal e execute os comandos abaixo para configurar o serviço independente:

```bash
# Clonar o repositório do microserviço
git clone [https://github.com/yViniciusGT/notificacao_ms.git](https://github.com/yViniciusGT/notificacao_ms.git)

# Entrar na pasta do projeto
cd notificacao_ms

# Criar o ambiente virtual
python -m venv venv

# Ativar a venv (Windows)
.\venv\Scripts\activate

# Ativar a venv (Linux/Mac)
# source venv/bin/activate

# Instalar dependências básicas
pip install django djangorestframework django-cors-headers

# Gerar e aplicar as migrações do banco de dados (incluindo as tabelas Empresa, Target e Notification)
python manage.py makemigrations notif_app
python manage.py migrate

# Criar usuário administrador para o painel
python manage.py createsuperuser

# Inicializar o servidor na porta 8001
python manage.py runserver 8001

Configuração Inicial no Admin (8001):

Acesse http://127.0.0.1:8001/admin/ no navegador.

Faça login com o usuário criado no comando createsuperuser.

Vá na tabela Empresas e clique em Adicionar.

Defina o nome como Portfolio e salve.

Copie o código Hash gerado automaticamente na tela.

## 2. Portfólio Principal (Porta 8000)
Abra um segundo terminal para configurar a aplicação principal:

# Clonar o repositório do portfólio
git clone [https://github.com/yViniciusGT/portfolio-django-uast.git](https://github.com/yViniciusGT/portfolio-django-uast.git)

# Entrar na pasta do projeto
cd portfolio-django-uast

# Criar o ambiente virtual
python -m venv venv

# Ativar a venv (Windows)
.\venv\Scripts\activate

# Ativar a venv (Linux/Mac)
# source venv/bin/activate

# Instalar as dependências do projeto
pip install django djangorestframework djangorestframework-simplejwt django-cors-headers

Antes de rodar o portfólio, abra o arquivo settings.py dele e adicione as variáveis abaixo no final do arquivo, inserindo o Hash gerado na porta 8001:

NOTIFICACAO_MS_URL = '[http://127.0.0.1:8001](http://127.0.0.1:8001)'
NOTIFICACAO_MS_API_KEY = 'COLE_AQUI_O_HASH_GERADO_NA_PORTA_8001'

Agora execute os comandos finais de inicialização no terminal do Portfólio:

# Rodar migrações do portfólio
python manage.py migrate

# Iniciar o servidor na porta padrão (8000)
python manage.py runserver

## 3. Roteiro de Testes da Integração
Com os dois servidores rodando juntos (portas 8000 e 8001), siga os passos para testar:

Validação: Acesse http://127.0.0.1:8000/portfolio/ e faça login. O ícone do Sino de Notificações deve aparecer no menu de navegação.

Teste Sem Conexão (Estado 'X'): Derrube o servidor do Microserviço no terminal (Ctrl+C). Em até 5 segundos, o contador do sino mudará para X (fundo cinza).

Teste Com Conexão Sem Mensagens (Estado '0'): Suba o Microserviço novamente (python manage.py runserver 8001). O contador mudará para 0 (fundo verde) caso não haja pendências.

Teste de Nova Notificação: Acesse o admin do microserviço (http://127.0.0.1:8001/admin/). Crie uma nova Notification vinculada ao user_id do usuário logado no portfólio (o modelo gerará e associará a tabela Target automaticamente). Salve o registro. O sino na porta 8000 atualizará com o número de mensagens pendentes (fundo vermelho) em até 5 segundos.

Teste de Leitura: Clique no sino, abra o dropdown e clique na notificação. O sistema enviará uma requisição PATCH, marcando a mensagem como lida e atualizando o contador dinamicamente.
