# Projeto Final: Sistema de Gestão Web para PME (Django)

Este repositório contém a aplicação web desenvolvida em Django para gestão de uma Pequena e Média Empresa (neste cenário específico, um Sistema de Gestão de Marcações para Serviços).

O sistema permite gerir Clientes, Serviços e Agendamentos (Appointments), possuindo funcionalidades de filtragem, detalhes interativos, backend validation e acesso protegido (autenticação de utilizadores). Toda a UI foi estilizada com recurso a Bootstrap 5 (via CDN).

## Tecnologias e Decisões
- **Framework**: Django (Python)
- **Base de Dados**: SQLite (ficheiro local padrão do Django)
- **UI/Estilos**: Bootstrap 5 (CDN) - não requer NPM ou build steps.
- **Formulários**: `django-crispy-forms` com o pack do Bootstrap 5 para uma renderização elegante.

## Pré-requisitos
- Python 3.8+ instalado no sistema.

## Guia de Instalação e Execução (Local)

Siga escrupulosamente os passos abaixo para configurar e executar o projeto no seu ambiente local:

### 1. Clonar o repositório
Abra o seu terminal/linha de comandos e clone o repositório:
```bash
git clone <URL_DO_SEU_REPOSITORIO>
cd sme_manager
```

### 2. Criar e ativar o ambiente virtual
É **obrigatório** o uso de um ambiente virtual para não afetar as bibliotecas do sistema.
No Windows:
```bash
python -m venv venv
.\venv\Scripts\activate
```
*(No macOS/Linux, utilize `source venv/bin/activate`)*

### 3. Instalar as dependências
Com o ambiente virtual ativado, instale todas as dependências a partir do ficheiro `requirements.txt` fornecido na raiz do projeto:
```bash
pip install -r requirements.txt
```

### 4. Aplicar as migrações da base de dados
Para inicializar o ficheiro SQLite e criar a estrutura das tabelas (Models), execute:
```bash
python manage.py makemigrations
python manage.py migrate
```

> **Nota**: Para conseguir aceder à área de administração (`/admin`), crie um super-utilizador após executar as migrações:
> ```bash
> python manage.py createsuperuser
> ```
> (Siga os passos solicitados no terminal para definir o _username_ e a _password_).

### 5. Iniciar o servidor de desenvolvimento
Finalmente, inicie o servidor:
```bash
python manage.py runserver
```

Aceda à aplicação no seu browser através do endereço: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## Funcionalidades e Validações
* **Autenticação**: Todos os formulários e listagens requerem login. Se tentar aceder a qualquer rota `/app/` será redirecionado para a página de Login.
* **Validações de Backend**: O formulário de Marcações (`Appointment`) verifica se a data/hora selecionada está no passado. O modelo `Service` impede a submissão de preços com valores negativos.
* **Filtragem**: Na Listagem de Marcações, pode filtrar por **nome do cliente** ou visualizar **Apenas Marcações Futuras**.

## Regras de Versionamento
O repositório já inclui o ficheiro `.gitignore` rigoroso que exclui a pasta do ambiente virtual (`venv/`), a base de dados em `sqlite3` e outros ficheiros redundantes como `__pycache__`.
