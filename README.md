
=====================================================================


# EsToDoList

> \[Sistema web de gerenciamento de tarefas, desenvolvido para facilitar a organização de atividades por meio de categorias, prazos, prioridades e status.]

<!-- Depois de tirar os prints (veja a seção "Telas"), você pode colocar o print da lista aqui, logo abaixo do título. -->

**Autor(a):** \[Carlos Eduardo Oliveira Santos]
**Turma:** \[Técnico em Desenvolvimento de Sistemas, 2026/2]
**Unidades curriculares:** Projetos de Software I - Programação Back-end - Banco de Dados
**Professores:** João Paulo Lepinsk de Macedo | Rafael Ribas de Lima
**Escola:** SENAI/SESI Itapeva

\---

## Sobre o projeto

\[O EsToDoList é uma aplicação web desenvolvida para auxiliar na organização e no gerenciamento de tarefas do dia a dia.

O sistema permite cadastrar atividades, adicionar descrições, definir categorias, estabelecer prazos e selecionar níveis de prioridade.

Além disso, oferece recursos para editar, concluir, reabrir e excluir tarefas, mantendo todas as informações armazenadas em um banco de dados MySQL.

O projeto foi desenvolvido como atividade prática do curso de Desenvolvimento de Sistemas, com o objetivo de aplicar conhecimentos de programação back-end, desenvolvimento web e banco de dados.]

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
* \[ ] Publicar o sistema na internet (deploy), previsto para a próxima aula

## Telas

<!--
Tire prints do sistema funcionando (tecla Windows + Shift + S) e salve na
pasta docs/prints do projeto. Troque os nomes abaixo pelos nomes dos seus
arquivos. Se a imagem não aparecer no GitHub, confira se o nome do arquivo
está igualzinho (maiúsculas e minúsculas contam) e se você fez o push da pasta.
Tire pelo menos: a tela de login, a lista de tarefas e o formulário.

|Login|Lista de tarefas|
|-|-|
|!\[Tela de login](docs/prints/login.png)|!\[Lista de tarefas](docs/prints/lista.png)|

|Nova tarefa|Tarefa concluída e botão Reabrir|
|-|-|
|!\[Formulário de nova tarefa](docs/prints/formulario.png)|!\[Tarefa concluída com o botão Reabrir](docs/prints/reabrir.png)|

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
git clone https://github.com/carlossantos0101/estodolistweb.git
cd estodolistweb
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

<!-- Confira se a árvore abaixo é a mesma da sua pasta. Se tiver arquivos a mais ou a menos, ajuste. -->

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

Uma das funcionalidades desenvolvidas durante o projeto foi a possibilidade de reabrir tarefas que já foram concluídas.

**O problema:** \[Antes dessa implementação, uma tarefa marcada como concluída não possuía uma opção para voltar ao status de pendente. Isso dificultava a correção de situações em que uma atividade havia sido concluída por engano.]

**Como resolvi:**

* Em `database.py`: \[Foi criada a `função reabrir_tarefa()`, responsável por atualizar o status da tarefa no banco de dados para Pendente, utilizando o comando SQL UPDATE.]
* Em `app.py`: \[ Foi criada a rota `/reabrir/<id>`, que verifica se a tarefa existe e se está concluída antes de realizar a alteração. A rota aceita apenas requisições POST.]
* Em `index.html`: \[Foi implementada uma condição com Jinja2 para exibir o botão Reabrir somente nas tarefas que possuem o status Concluída.

]

**O que aprendi / maior dificuldade:** \[Com essa implementação, foi possível compreender melhor a integração entre Python, Flask, HTML e MySQL, além de trabalhar com rotas, condições e atualização de registros no banco de dados.]

## Limitações conhecidas

* O sistema utiliza um único usuário de acesso, sem funcionalidade de cadastro de novos usuários.

* As informações de autenticação e conexão com o banco ainda precisam de uma configuração mais segura.

* A aplicação está preparada para execução local e ainda não possui publicação em um servidor de produção.

## Próximos passos

* \[ ] Publicar o sistema na internet (deploy)
* \[ ] Mover os segredos do código para variáveis de ambiente
* \[ ] \[Uma ideia sua: filtrar por categoria, ordenar por prazo, buscar por nome...]

## Autor(a)

**\[Carlos Eduardo Oliveira Santos]**

* GitHub: [https://github.com/carlossantos0101](https://github.com/carlossantos0101)
* E-mail: \[carlosed.santos.senai@gmail.com]

<!-- Projeto desenvolvido para fins de estudo na disciplina de Projetos de Software I. -->

