# EsToDoList

O EsToDoList é um sistema que ajuda estudantes a organizar suas tarefas, controlar prazos e melhorar sua rotina de estudos.


**Autor(a):** Gustavo Saturnino de Camargo Oliveira
**Turma:** Técnico em Desenvolvimento de Sistemas, 2026/2°B
**Unidades curriculares:** Projetos de Software I - Programação Back-end - Banco de Dados
**Professores:** João Paulo Lepinsk de Macedo | Rafael Ribas de Lima
**Escola:** SENAI/SESI Itapeva CE399

\---

## Sobre o projeto

O Estodolist resolve a falta de organização, esquecimento de tarefas e prazos dos estudantes. Ele é usado principalmente por estudantes que precisam organizar melhor sua rotina. É possível adicionar, editar, excluir, definir prazos, categorias, prioridades, entre outras possibilidades. Assim, o estudante consegue se organizar melhor e resolver sua vida. 

## Funcionalidades

* \[x] Entrar no sistema com login e sair (logout)
* \[x] Proteger as páginas: sem login, o sistema manda para a tela de entrada
* \[x] Cadastrar tarefa, com nome, descrição, categoria, prazo e prioridade
* \[x] Listar as tarefas, com a prioridade e o status de cada uma
* \[x] Validar o formulário (campos obrigatórios e prazo válido)
* \[x] Concluir tarefa
* \[x] Editar tarefa
* \[x] Excluir tarefa, com tela de confirmação
* \[x] Reabrir tarefa concluída (desafio da Aula 19)
* \[x] Publicar o sistema na internet (deploy), previsto para a próxima aula
* \[x] \[Outra funcionalidade que você criou, se houver]

## Telas

|Login|Lista de tarefas|

|-|-|
|![Tela de login](docs/prints/login.png)|![Lista de tarefas](docs/prints/lista.png)|

|Nova tarefa|Tarefa concluída e botão Reabrir|

|-|-|
|![Formulário de nova tarefa](docs/prints/formulario.png)|![Tarefa concluída com o botão Reabrir](docs/prints/reabrir.png)|

## Tecnologias usadas

|Parte|Tecnologia|
|-|-|
|Linguagem|Python 3|
|Framework web|Flask|
|Páginas (templates)|HTML com Jinja|
|Estilo|Tailwind CSS (pela CDN) e um `style.css`|
|Banco de dados|MySQL|
|Conexão com o banco|mysql-connector-python|
|Controle de versão|Git e GitHub|

## Como rodar no seu computador

### O que você precisa ter instalado

* Python 3 (confira com `python --version`)
* MySQL Server e MySQL Workbench
* Git

### Passo a passo

**1. Baixe o projeto**

```
git clone https://github.com/\[SEU-USUARIO]/\[NOME-DO-REPOSITORIO].git
cd \[NOME-DO-REPOSITORIO]
```

**2. Instale as bibliotecas**

```
pip install flask mysql-connector-python
```

**3. Crie o banco de dados**

Abra o arquivo `scriptbd.sql` no MySQL Workbench e clique no raio para executar.

> \*\*Atenção:\*\* esse script apaga o banco `estodolist` e todas as tarefas cadastradas toda vez que é executado.

**4. Confira a conexão com o banco**

No arquivo `database.py`, na função `conectar`, confira se `host`, `user`, `password` e `database` são os do **seu** MySQL.

**5. Ligue o sistema**

```
python app.py
```

**6. Abra no navegador**

Acesse `http://localhost:5000`. O login de teste está definido no início do `app.py` (`ADMIN\_EMAIL` e `ADMIN\_SENHA`).

## Estrutura do projeto

```
EsToDoList/
├── app.py                 # Rotas do site (o "cérebro")
├── database.py            # Funções que conversam com o banco (SQL)
├── scriptbd.sql           # Cria o banco e a tabela
├── static/
│   └── style.css          # Estilos próprios
├── templates/
│   ├── base.html          # Molde de todas as páginas
│   ├── \_mensagens.html    # Mensagens (flash) de aviso
│   ├── index.html         # Lista de tarefas
│   ├── formulario.html    # Cadastrar e editar tarefa
│   ├── confirmar\_exclusao.html
│   └── login.html
└── README.md
```

## Rotas do sistema

|Rota|Método|O que faz|
|-|-|-|
|`/`|GET|Mostra a lista de tarefas|
|`/login`|GET e POST|Mostra o formulário e confere e-mail e senha|
|`/logout`|GET|Encerra o acesso e volta para o login|
|`/adicionar`|GET e POST|Mostra o formulário e cadastra a tarefa|
|`/editar/<id>`|GET e POST|Mostra o formulário preenchido e salva a alteração|
|`/concluir/<id>`|POST|Muda o status da tarefa para Concluída|
|`/reabrir/<id>`|POST|Volta a tarefa concluída para Pendente|
|`/excluir/<id>`|GET e POST|Pede a confirmação e apaga a tarefa|

## Banco de dados

Tabela `tarefa`:

|Coluna|Tipo|Observação|
|-|-|-|
|`idTarefa`|INT|Chave primária, numerada sozinha pelo MySQL|
|`nomeTarefa`|VARCHAR(30)|Obrigatório|
|`descricao`|VARCHAR(100)|Opcional|
|`categoria`|VARCHAR(30)|Obrigatório|
|`dataPrazo`|DATE|Obrigatório|
|`prioridade`|ENUM|`ALTA`, `MEDIA` ou `BAIXA`|
|`status`|ENUM|`Pendente`, `Concluída` ou `Não realizada` (padrão: Pendente)|

## Desafio da Aula 19: reabrir tarefa

**O problema:** \Ele é útil porque, ao clicar sem querer em "concluir", não havia a opção de reabrir a tarefa, agora com o botão reabrir isso é possível.

**Como resolvi:**

* Em `database.py`: \A função reabrir_tarefa altera o status de uma tarefa de concluída para pendente, utilizando o comando SQL UPDATE.
* Em `app.py`: \A rota reabrir confere se a tarefa existe e se está concluída antes de reabri-la. Ela aceita somente POST para evitar que a ação seja executada apenas ao acessar um link.
* Em `index.html`: \O botão de reabrir aparece somente nas tarefas concluídas por meio de uma condição {% if %}, que verifica o status da tarefa.

**O que aprendi / maior dificuldade:** \Aprendi a desenvolver um sistema utilizando Python, flask, jinja, mysql, tailwind, html, além do CRUD. Minha maior dificuldade foi corrigir erros e algumas funções complexas de entender.

## Limitações conhecidas

* A chave secreta da sessão, a senha do MySQL e o login de teste ainda estão escritos **dentro do código**. Isso é aceitável só no seu computador. Antes de publicar o sistema na internet, esses segredos vão para variáveis de ambiente (assunto da próxima aula).
* Existe um único usuário de teste; não há cadastro de usuários.
* \Não possui notificações automáticas para lembrar os estudantes dos prazos.

## Próximos passos

* \[ ] Publicar o sistema na internet (deploy)
* \[ ] Mover os segredos do código para variáveis de ambiente
* \[ ] \Local de buscar e pesquisar as tarefas.

## Autor(a)

**\Gustavo Saturnino de Camargo Oliveira**

* GitHub: ....
* E-mail: gustavo.saturnino.senai@gmail.com

Projeto desenvolvido para fins de estudo na disciplina de Projetos de Software I.

