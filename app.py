from flask import Flask, render_template, request, session, redirect, flash
from database import (consultar_tarefas, inserir_tarefa, buscar_tarefa, concluir_tarefa, reabrir_tarefa, alterar_tarefa, apagar_tarefa) 
import os 
from datetime import date
from dotenv import load_dotenv

# Lista de categorias que aparecem no <select> do formulario.html
CATEGORIAS = ["Escola", "Trabalho", "Projetos", "Pessoal", "Saúde", "Outros"]

load_dotenv()  # Carrega as variáveis de ambiente do arquivo .env

app = Flask(__name__, static_folder="public", static_url_path="")

app.secret_key = os.environ["SECRET_KEY"]  # Chave secreta para sessões
ADMIN_EMAIL = os.environ["ADMIN_EMAIL"]  # E-mail do administrador
ADMIN_SENHA = os.environ["ADMIN_SENHA"]  # Senha do administrador

app.config.update(
    SESSION_COOKIE_HTTPONLY=True, # Cookie de sessão só acessível via HTTP
    SESSION_COOKIE_SAMESITE="Lax", # Cookie de sessão só enviado para o mesmo site
    SESSION_COOKIE_SECURE= os.environ.get("SESSION_COOKIE_SECURE") == "1",
)

# Função que CONFERE os dados da tarefa e devolve uma lista de erros.
# Lista vazia = tudo certo. Lista com itens = algo errado.
def validar_tarefa(nome, descricao, categoria, prazo, prioridade, prazo_atual=None):
    erros = []
    # Nome: entre 5 e 30 caracteres e nao pode ser so numeros
    if len(nome) < 5 or len(nome) > 30 or nome.isdigit():
        erros.append("Nome: de 5 a 30 caracteres, não só números.")
    # Descricao: no maximo 100 caracteres
    if len(descricao) > 100:
        erros.append("Descrição: no máximo 100 caracteres.")
    # Categoria: so aceita valores da lista CATEGORIAS (bloqueia adulteracao no HTML)
    if categoria not in CATEGORIAS:
        erros.append("Categoria inválida.")
    # Prioridade: so aceita ALTA, MEDIA ou BAIXA
    if prioridade not in ("ALTA", "MEDIA", "BAIXA"):
        erros.append("Prioridade inválida.")
    # Prazo (data): nao pode ser vazio nem estar no passado
    if not prazo:
        erros.append("Data de prazo é obrigatória.")
    else:
        try:
            data = date.fromisoformat(prazo)   # texto "2026-11-23" vira data
            if data < date.today() and prazo != prazo_atual:            # data menor que hoje = passou
                erros.append("A data de prazo não pode estar no passado.")
        except ValueError:                     # data em formato invalido
            erros.append("Data de prazo inválida.")
    return erros                               # SEMPRE devolve a lista

@app.route("/")  # HomePage - Página Inicial
def home():
    if "login" not in session:                 # se nao estiver logado...
        return redirect("/login")              # ...manda pro login

    # Usuário logado: consulta as tarefas e envia para o template
    tarefas = consultar_tarefas()  # Chama a função consultar_tarefas() do database.py
    return render_template("index.html", tarefas=tarefas)  # Passa a lista de tarefas para o HTML


# -----------------------------------------
# Rota de Login
@app.route("/login", methods=["GET", "POST"])
def login():
    if "login" in session:                     # ja logado? volta pra home
        return redirect("/")

    if request.method == "GET":                # GET = so abrir a pagina
        return render_template("login.html")

    # POST = usuario clicou "Entrar"
    email = request.form.get("email")  # Pegando o email que estava no form HTML
    senha = request.form.get("senha")  # Essa informação está no atributo name

    if email == ADMIN_EMAIL and senha == ADMIN_SENHA:
        session["login"] = True  # Cria a sessão login
        return redirect("/")  # Redireciona para a rota inicial
    else:
        return render_template("login.html", msgerro="E-mail ou senha estão incorretos!")


# -----------------------------------------
# Rota para adicionar tarefa
@app.route("/adicionar", methods=["GET", "POST"])
def adicionar():
    if request.method == "GET":                # GET = abrir o formulario
        return render_template("formulario.html", categorias=CATEGORIAS, dados={}, erros=[])

    # --- A partir daqui e POST (usuario clicou Salvar) ---
    # ler o POST aqui (request.form.get le o campo pelo atributo name)
    nome_tarefa = request.form.get("nome_tarefa", "").strip()
    descricao = request.form.get("descricao", "").strip()
    categoria = request.form.get("categoria", "").strip()
    data_prazo = request.form.get("data_prazo", "").strip()
    prioridade = request.form.get("prioridade", "").strip()

    erros = validar_tarefa(nome_tarefa, descricao, categoria, data_prazo, prioridade)  # CHAMA a validacao

    if erros:                                  # se tem erro...
        return render_template("formulario.html", categorias=CATEGORIAS,  # ...volta pro form
                               dados={"nome_tarefa": nome_tarefa, "descricao": descricao,
                                      "categoria": categoria, "data_prazo": data_prazo,
                                      "prioridade": prioridade}, erros=erros)

    if inserir_tarefa(nome_tarefa, descricao, categoria, data_prazo, prioridade):  # tenta salvar
        flash("Tarefa adicionada com sucesso!")      # recado temporario (some no proximo refresh)
    else:
        flash("Não foi possível salvar. Confira a conexão com o banco.")
    return redirect("/")                       # volta pra home

# -----------------------------------------
# Rota para concluir tarefa
# <int:idtarefa> = pega o numero da tarefa que vem na URL (ex: /concluir/18)
# So aceita POST (o botao "Concluir" envia o form)
@app.route("/concluir/<int:idtarefa>", methods=["POST"])
def concluir(idtarefa):
    tarefa = buscar_tarefa(idtarefa)           # procura a tarefa no banco
    if tarefa is None or tarefa["status"] == "Concluída":  # nao existe ou ja concluida
        flash("Não há o que concluir nessa tarefa.")
    elif concluir_tarefa(idtarefa):            # tentou marcar como concluida
        flash("Tarefa concluída. Bom trabalho!")
    else:
        flash("Não foi possível concluir a tarefa.")
    return redirect("/")                       # volta pra home


#------------------------------------------------

# Rota para reabrir tarefa concluida
# <int:idtarefa> = pega o numero da tarefa que vem na URL (ex: /reabrir/18)
# So aceita POST (o botao "Reabrir" envia o form)
@app.route("/reabrir/<int:idtarefa>", methods=["POST"])
def reabrir(idtarefa):
    tarefa = buscar_tarefa(idtarefa)           # procura a tarefa no banco
    if tarefa is None or tarefa["status"] != "Concluída":  # nao existe ou nao esta concluida
        flash("Não há o que reabrir nessa tarefa.")
    elif reabrir_tarefa(idtarefa):             # tenta reabrir (status -> Pendente)
        flash("A tarefa foi reaberta.")
    else:
        flash("Não foi possível reabrir a tarefa.")
    return redirect("/")                       # volta pra home


# -----------------------------------------
# Rota para excluir tarefa
# GET = mostra a pagina de confirmacao | POST = apaga de verdade
@app.route("/excluir/<int:idtarefa>", methods=["GET", "POST"])
def excluir(idtarefa):
    tarefa = buscar_tarefa(idtarefa)           # procura a tarefa antes de excluir
    if tarefa is None:                         # se nao existir...
        flash("Tarefa não encontrada.")
        return redirect("/")
    if request.method == "GET":                # GET = so mostra a confirmacao
        return render_template("confirmar_exclusao.html", tarefa=tarefa)
    apagar_tarefa(idtarefa)                    # POST = apaga do banco
    flash("Tarefa excluída.")
    return redirect("/")

@app.route("/editar/<int:idtarefa>", methods=["GET", "POST"])
def editar(idtarefa):
    tarefa = buscar_tarefa(idtarefa)
    if tarefa is None:
        flash("Tarefa não encontrada.")
        return redirect("/")

    if request.method == "GET":
        return render_template("formulario.html", categorias=CATEGORIAS, dados=tarefa, erros=[])

    # POST : nome vazio mantém o valor atual
    nome_tarefa = request.form.get("nome_tarefa", "").strip()
    nome_tarefa = nome_tarefa or tarefa["nome_tarefa"]
    descricao = request.form.get("descricao", "").strip()
    categoria = request.form.get("categoria", "").strip()
    prazo_atual = tarefa["data_prazo"].isoformat()  # pega a data atual da tarefa
    data_prazo = request.form.get("data_prazo", "") or prazo_atual  # se vazio, mantém a data atual
    prioridade = request.form.get("prioridade", "")

    # Passo 6 : Validar os campos aqui
    erros = validar_tarefa(nome_tarefa, descricao, categoria, data_prazo, prioridade, prazo_atual)
    if erros:
        return render_template("formulario.html", categorias=CATEGORIAS,
                               dados=request.form, erros=erros)

    # Passo 7 : Gravar no banco aqui
    if alterar_tarefa(idtarefa, nome_tarefa, descricao, categoria, data_prazo, prioridade):
        flash("Tarefa atualizada.")
    else:
        flash("Não foi possível atualizar a tarefa.")
    return redirect("/")



# Rota Logout
@app.route("/logout")
def logout():
    session.clear()  # Apaga a lista sessão
    flash("Você saiu do sistema.")
    return redirect("/login")

@app.before_request
def proteger_rotas():
    publicas = ("login", "static")
    if request.endpoint not in publicas and not session.get("login"):
        return redirect("/login")

# --------------------------------------
# Tratamento de erro - Código 404
@app.errorhandler(404)
def not_found(erro):
    return render_template("erro404.html"), 404


if __name__ == "__main__":
    app.run(debug=True, port=5000)
    # host='0.0.0.0' Habilita o IP Público