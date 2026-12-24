# Nome do Projeto

> Projeto de desenvolvimento individual para consolidar conhecimentos de engenharia de software. Consiste numa API que consome dados de uma base de dados PostgreSQL relativos a utilizadores, tarefas associados ao mesmo (relação 1:N) e com possibilidade de marcar como concluida, ver lista de tarefas (concluidas ou pendentes) e por prioridade.

<!-- Podes adicionar badges aqui (ex: shields.io) para indicar versão, licença, estado do build, etc. -->
![Estado](https://img.shields.io/badge/estado-em%20desenvolvimento-yellow)
![Licença](https://img.shields.io/badge/licença-MIT-blue)

---

## 📋 Índice

* [Sobre o Projeto](#-sobre-o-projeto)
* [Funcionalidades](#-funcionalidades)
* [Tecnologias Utilizadas](#-tecnologias-utilizadas)
* [Pré-requisitos](#-pré-requisitos)
* [Instalação](#-instalação)
* [Como Usar](#-como-usar)
* [Contribuição](#-contribuição)
* [Licença](#-licença)
* [Contacto](#-contacto)

---

## 📖 Sobre o Projeto

Desenvolvi este projeto para evoluir e consolidar os conhecimentos que tenho de engenharia de software. Pensei que fosse um repositório que fica sempre bem em portefólio no github. Ligar a uma base de dados, para permanÊncia de dados, autenticação e segurança (através de hash password e tokens, com argon2 e jwt), migrações Alembic para gerir possíveis alterações das tabelas, SQLAlchemy são várias das tecnologias presentes neste projeto.


---

## ✨ Funcionalidades

* [x] Autenticação e gestão de utilizadores (relação 1:N com tarefas)
* [x] Criação de tarefas ("nascem" como pendentes) e marcação como concluídas
* [x] Listagem de tarefas (concluídas ou pendentes) e organização por prioridade
* [ ] Organização de tarefas por semana (vista de calendário)

---

## 🔐 Segurança, Perfis e Migrações

* **Coluna `cargo`:** em `utilizadores`, `cargo` é `VARCHAR(120)`, `NOT NULL` com valor por omissão `'user'` no servidor (`server_default`), mantendo o registo público preso a `"user"` e normalizando valores vazios/nulos na camada de aplicação.
* **Migrações Alembic:** após alinhar o histórico de revisões e recriar as tabelas no schema `public` do PostgreSQL, a base de dados fica sincronizada com `alembic upgrade head`.
* **Testes:** os testes de API usam `dependency_overrides` com SQLite em memória para não depender do estado do PostgreSQL local.

---

## 🛠️ Tecnologias Utilizadas

Lista as principais linguagens, frameworks e ferramentas que usaste:

* **Linguagem:** Python
* **Framework Web & Servidor:** FastAPI, Uvicorn
* **Base de Dados & ORM:** PostgreSQL (`psycopg2`), SQLAlchemy
* **Migrações:** Alembic
* **Validação & Configuração:** Pydantic, Pydantic Settings, Python-dotenv
* **Segurança & Autenticação:** Pwdlib, Argon2 (`argon2-cffi`)
* **Testes:** Pytest, HTTPX

---

## ⚙️ Pré-requisitos

Antes de começar, garante que tens instalado na tua máquina:

* **Python** (versão 3.10 ou superior)
* **PostgreSQL** (ativo localmente ou via contentor Docker)
* **Git**

---

## 🚀 Instalação

Segue estes passos para correr o projeto localmente:

1. **Clona o repositório:**
   ```bash
   git clone [https://github.com/manelcorreia/tarefas_to_do.git](https://github.com/manelcorreia/tarefas_to_do.git)
   cd tarefas_to_do
   ```

2. **Cria e ativa o ambiente virtual:**
   ```bash
   python -m venv .venv
   # No Windows:
   .venv\Scripts\activate
   # No Linux/macOS:
   source .venv/bin/activate 
   ```

3. **Instala as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configura as variáveis de ambiente** *(se aplicável)*:
   Renomeia o ficheiro `.env.example` para `.env` e preenche os dados necessários.
   ```env
   DATABASE_URL=postgresql://utilizador:password@localhost:5432/nome_da_bd
   SECRET_KEY=a_tua_chave_secreta
   ```

5. **Aplica as migrações da base de dados
   ```bash
   alembic upgrade head

---

## 💻 Como Usar

1. **Inicia o servidor de desenvolvimento:**
   *(Ajusta o caminho caso o ficheiro principal esteja dentro de uma pasta, por exemplo `app/main.py`)*
   ```bash
   fastapi dev main.py
   ```
   Ou através do Uvicorn:
   ```bash
   uvicorn main:app --reload
   ```

2. **Acede à API e à documentação interativa:**
   * **API Base:** `http://127.0.0.1:8000`
   * **Swagger UI:** `http://127.0.0.1:8000/docs`
   * **ReDoc:** `http://127.0.0.1:8000/redoc`

3. **Executa os testes automatizados:**
   ```bash
   pytest
   ```

---

## 🤝 Contribuição

As contribuições são o que tornam a comunidade open-source um lugar incrível. Qualquer contribuição que faças será **muito apreciada**.

1. Faz um *Fork* do projeto
2. Cria uma *Branch* para a tua funcionalidade (`git checkout -b feature/NovaFuncionalidade`)
3. Faz *Commit* das tuas alterações (`git commit -m 'Adiciona NovaFuncionalidade'`)
4. Faz *Push* para a *Branch* (`git push origin feature/NovaFuncionalidade`)
5. Abre um *Pull Request*

---

## 📝 Licença

Distribuído sob a licença MIT. Consulta o ficheiro `LICENSE` para mais informações.

---

## 📬 Contacto

**Manuel Correia** - https://www.linkedin.com/in/manuel-correia-4aa254276/ 

**mpc.manuelcorreia@gmail.com**

Link do Projeto: https://github.com/manelcorreia/tarefas_to_do