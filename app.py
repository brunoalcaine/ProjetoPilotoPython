from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime
import db_postgres as db  # usa o PostgreSQL
from flask import jsonify


app = Flask(__name__)

# Inicializa o banco
db.init_db()


# =======================
# Página inicial
# =======================
@app.route("/")
def index():
    return render_template("index.html")


# =======================
# CLIENTES
# =======================

@app.route("/cliente_cadastro", methods=["GET", "POST"])
def cliente_cadastro():
    """Página para cadastrar um novo cliente"""
    if request.method == "POST":
        nome = request.form["nome"]
        sobrenome = request.form["sobrenome"]
        email = request.form["email"]
        telefone = request.form["telefone"]
        endereco = request.form["endereco"]

        db.inserir_cliente(nome, sobrenome, email, telefone, endereco)
        return render_template("cliente/cliente_cadastro_sucesso_modal.html", nome=nome, sobrenome=sobrenome)

    return render_template("cliente/cliente_cadastro.html")


@app.route("/cliente_lista")
def cliente_lista():
    """Lista todos os clientes cadastrados"""
    lista = db.listar_clientes()   # função renomeada no db
    return render_template("cliente/cliente_lista.html", clientes=lista)


@app.route("/cliente_editar/<int:id>", methods=["GET", "POST"])
def cliente_editar(id):
    """Edita um cliente existente"""
    conn = db.conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clientes WHERE id = %s", (id,))
    cliente = cursor.fetchone()
    conn.close()

    if not cliente:
        return f"Cliente com id {id} não encontrado! <a href='/clientes_lista'>Voltar</a>"

    if request.method == "POST":
        nome = request.form["nome"]
        sobrenome = request.form["sobrenome"]
        email = request.form["email"]
        telefone = request.form["telefone"]
        endereco = request.form["endereco"]

        db.editar_cliente(id, nome, sobrenome, email, telefone, endereco)
        return render_template("cliente/cliente_editar_sucesso_modal.html", nome=nome, sobrenome=sobrenome)

    return render_template("cliente/cliente_editar.html", cliente=cliente)


@app.route("/cliente_excluir/<int:id>")
def cliente_excluir(id):
    """Exclui um cliente do banco"""
    conn = db.conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM clientes WHERE id = %s", (id,))
    conn.commit()
    conn.close()

    return render_template("cliente/cliente_excluir_sucesso_modal.html")




# =======================
# PRODUTOS
# =======================

@app.route("/produto_cadastro", methods=["GET", "POST"])
def produto_cadastro():
    """Página para cadastrar um novo produto"""
    if request.method == "POST":
        nome = request.form["nome"]
        descricao = request.form["descricao"]
        preco = float(request.form["preco"])

        db.inserir_produto(nome, descricao, preco)
        return render_template("produto/produto_cadastro_sucesso_modal.html", nome=nome)

    return render_template("produto/produto_cadastro.html")


@app.route("/produto_lista")
def produto_lista():
    """Lista todos os produtos cadastrados"""
    lista = db.listar_produtos()
    return render_template("produto/produto_lista.html", produtos=lista)


@app.route("/produto_editar/<int:id>", methods=["GET", "POST"])
def produto_editar(id):
    """Edita um produto existente"""
    conn = db.conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM produtos WHERE id = %s", (id,))
    produto = cursor.fetchone()
    conn.close()

    if not produto:
        return f"Produto com id {id} não encontrado! <a href='/produtos_lista'>Voltar</a>"

    if request.method == "POST":
        nome = request.form["nome"]
        descricao = request.form["descricao"]
        preco = float(request.form["preco"])

        db.editar_produto(id, nome, descricao, preco)

        # 🔹 Redireciona para tela de sucesso estilizada
        return render_template("produto/produto_editar_sucesso_modal.html", nome=nome)

    return render_template("produto/produto_editar.html", produto=produto)



@app.route("/produto_excluir/<int:id>")
def produto_excluir(id):
    """Exclui um produto do banco"""
    conn = db.conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM produtos WHERE id = %s", (id,))
    conn.commit()
    conn.close()

    return render_template("produto/produto_excluir_sucesso_modal.html")


# =======================
# SERVIÇOS
# =======================

@app.route("/servico_cadastro", methods=["GET", "POST"])
def servico_cadastro():
    """Página para cadastrar um novo serviço"""
    if request.method == "POST":
        nome = request.form["nome"]
        descricao = request.form["descricao"]
        preco = float(request.form["preco"])

        db.inserir_servico(nome, descricao, preco)
        return render_template("servico/servico_cadastro_sucesso_modal.html", nome=nome)

    return render_template("servico/servico_cadastro.html")


@app.route("/servico_lista")
def servico_lista():
    """Lista todos os serviços cadastrados"""
    lista = db.listar_servicos()
    return render_template("servico/servico_lista.html", servicos=lista)


@app.route("/servico_editar/<int:id>", methods=["GET", "POST"])
def servico_editar(id):
    conn = db.conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM servicos WHERE id = %s", (id,))
    servico = cursor.fetchone()
    conn.close()

    if not servico:
        return f"Serviço com ID {id} não encontrado! <a href='/servico_lista'>Voltar</a>"

    if request.method == "POST":
        nome = request.form["nome"]
        descricao = request.form["descricao"]
        preco = float(request.form["preco"])

        db.editar_servico(id, nome, descricao, preco)
        return render_template("servico/servico_editar_sucesso_modal.html", nome=nome)

    return render_template("servico/servico_editar.html", servico=servico)


@app.route("/servico_excluir/<int:id>")
def servico_excluir(id):
    """Exclui um serviço do banco"""
    conn = db.conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM servicos WHERE id = %s", (id,))
    conn.commit()
    conn.close()

    return render_template("servico/servico_excluir_sucesso_modal.html")


# =======================
# VENDAS
# =======================

@app.route("/venda_registro", methods=["GET", "POST"])
def venda_registro():
    conn = db.conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, sobrenome FROM clientes ORDER BY nome ASC")
    clientes = cursor.fetchall()
    cursor.execute("SELECT id, nome, preco FROM produtos ORDER BY nome ASC")
    produtos = cursor.fetchall()
    cursor.execute("SELECT id, nome, preco FROM servicos ORDER BY nome ASC")
    servicos = cursor.fetchall()
    conn.close()

    if request.method == "POST":
        data_venda = request.form["data_venda"]
        cliente_id = int(request.form["cliente_id"])

        # Captura listas de produtos e quantidades
        produto_ids = request.form.getlist("produto_id[]")
        quantidades_produto = request.form.getlist("quantidade_produto[]")

        # Captura listas de serviços e quantidades
        servico_ids = request.form.getlist("servico_id[]")
        quantidades_servico = request.form.getlist("quantidade_servico[]")

        # Monta lista estruturada
        produtos_selecionados = []
        for pid, qtd in zip(produto_ids, quantidades_produto):
            if pid and qtd:
                p = next((p for p in produtos if str(p[0]) == pid), None)
                if p:
                    produtos_selecionados.append({
                        "id": int(pid),
                        "quantidade": int(qtd),
                        "preco": float(p[2])
                    })

        servicos_selecionados = []
        for sid, qtd in zip(servico_ids, quantidades_servico):
            if sid and qtd:
                s = next((s for s in servicos if str(s[0]) == sid), None)
                if s:
                    servicos_selecionados.append({
                        "id": int(sid),
                        "quantidade": int(qtd),
                        "preco": float(s[2])
                    })

        # Salva no banco
        db.registrar_venda(data_venda, cliente_id, produtos_selecionados, servicos_selecionados)
        return render_template("venda/venda_registro_sucesso_modal.html")

    return render_template("venda/venda_registro.html", clientes=clientes, produtos=produtos, servicos=servicos)


@app.route("/venda_lista", methods=["GET", "POST"])
def venda_lista():
    conn = db.conectar()
    cursor = conn.cursor()

    data_inicio = request.args.get("data_inicio")
    data_fim = request.args.get("data_fim")

    query = """
        SELECT 
            v.id,
            v.data_venda,
            c.nome || ' ' || c.sobrenome AS cliente,
            v.valor_total
        FROM vendas v
        JOIN clientes c ON v.cliente_id = c.id
    """
    filtros = []
    parametros = []

    if data_inicio and data_fim:
        query += " WHERE v.data_venda BETWEEN %s AND %s"
        parametros.extend([data_inicio, data_fim])

    query += " ORDER BY v.data_venda DESC"

    cursor.execute(query, tuple(parametros))
    vendas = cursor.fetchall()

    # ✅ Soma o total de vendas
    total_vendas = sum(v[3] for v in vendas if v[3])

    conn.close()
    return render_template("venda/venda_lista.html", vendas=vendas, total_vendas=total_vendas)



@app.route("/venda_detalhe/<int:id>")
def venda_detalhe(id):
    conn = db.conectar()
    cursor = conn.cursor()

    # Venda principal
    cursor.execute("""
        SELECT v.id, v.data_venda, c.nome || ' ' || c.sobrenome AS cliente, v.valor_total
        FROM vendas v
        JOIN clientes c ON v.cliente_id = c.id
        WHERE v.id = %s
    """, (id,))
    venda = cursor.fetchone()

    # Produtos da venda
    cursor.execute("""
        SELECT p.nome, vp.quantidade, vp.valor_unitario
        FROM venda_produtos vp
        JOIN produtos p ON vp.produto_id = p.id
        WHERE vp.venda_id = %s
    """, (id,))
    produtos = cursor.fetchall()

    # Serviços da venda
    cursor.execute("""
        SELECT s.nome, vs.quantidade, vs.valor_unitario
        FROM venda_servicos vs
        JOIN servicos s ON vs.servico_id = s.id
        WHERE vs.venda_id = %s
    """, (id,))
    servicos = cursor.fetchall()

    conn.close()

    return render_template(
        "venda/venda_detalhe.html",
        venda=venda,
        produtos=produtos,
        servicos=servicos
    )



@app.route("/venda_editar/<int:id>", methods=["GET", "POST"])
def venda_editar(id):
    conn = db.conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, data_venda, cliente_id, valor_total FROM vendas WHERE id = %s", (id,))
    venda = cursor.fetchone()

    cursor.execute("SELECT id, nome, sobrenome FROM clientes ORDER BY nome ASC")
    clientes = cursor.fetchall()
    conn.close()

    if not venda:
        return f"Venda com id {id} não encontrada! <a href='/venda_lista'>Voltar</a>"

    if request.method == "POST":
        data_venda = request.form["data_venda"]
        cliente_id = request.form["cliente_id"]
        valor_total = request.form["valor_total"]

        conn = db.conectar()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE vendas
            SET data_venda = %s, cliente_id = %s, valor_total = %s
            WHERE id = %s
        """, (data_venda, cliente_id, valor_total, id))
        conn.commit()
        conn.close()

        return render_template("venda/venda_editar_sucesso_modal.html")

    return render_template("venda/venda_editar.html", venda=venda, clientes=clientes)


@app.route("/venda_excluir/<int:id>")
def venda_excluir(id):
    conn = db.conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM vendas WHERE id = %s", (id,))
    conn.commit()
    conn.close()
    return render_template("venda/venda_excluir_sucesso_modal.html")


# =======================
# FORNECEDORES
# =======================


@app.route("/fornecedor_cadastro", methods=["GET", "POST"])
def fornecedor_cadastro():
    if request.method == "POST":
        nome = request.form["nome"]
        email = request.form["email"]
        telefone = request.form["telefone"]
        endereco = request.form["endereco"]

        db.inserir_fornecedor(nome, email, telefone, endereco)
        return render_template("fornecedor/fornecedor_cadastro_sucesso_modal.html")

    return render_template("fornecedor/fornecedor_cadastro.html")


@app.route("/fornecedor_lista")
def fornecedor_lista():
    dados = db.listar_fornecedores()
    return render_template("fornecedor/fornecedor_lista.html", fornecedores=dados)


@app.route("/fornecedor_editar/<int:id>", methods=["GET", "POST"])
def fornecedor_editar(id):
    """Editar fornecedor"""
    conn = db.conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM fornecedores WHERE id = %s", (id,))
    fornecedor = cursor.fetchone()
    conn.close()

    if not fornecedor:
        return f"Fornecedor com ID {id} não encontrado! <a href='/fornecedor_lista'>Voltar</a>"

    if request.method == "POST":
        nome = request.form["nome"]
        email = request.form["email"]
        telefone = request.form["telefone"]
        endereco = request.form["endereco"]

        conn = db.conectar()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE fornecedores
            SET nome = %s, email = %s, telefone = %s, endereco = %s
            WHERE id = %s
        """, (nome, email, telefone, endereco, id))
        conn.commit()
        conn.close()

        return render_template("fornecedor/fornecedor_editar_sucesso_modal.html", nome=nome)

    return render_template("fornecedor/fornecedor_editar.html", fornecedor=fornecedor)


@app.route("/fornecedor_excluir/<int:id>")
def fornecedor_excluir(id):
    """Excluir fornecedor"""
    conn = db.conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM fornecedores WHERE id = %s", (id,))
    conn.commit()
    conn.close()

    return render_template("fornecedor/fornecedor_excluir_sucesso_modal.html")


# =======================
# ESOQUE
# =======================

@app.route("/estoque_cadastro", methods=["GET", "POST"])
def estoque_cadastro():
    conn = db.conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome FROM produtos ORDER BY nome ASC")
    produtos = cursor.fetchall()
    cursor.execute("SELECT id, nome FROM fornecedores ORDER BY nome ASC")
    fornecedores = cursor.fetchall()
    conn.close()

    if request.method == "POST":
        produto_id = request.form["produto_id"]
        fornecedor_id = request.form["fornecedor_id"]
        marca = request.form["marca"]
        quantidade = int(request.form["quantidade"])
        data_entrada = request.form["data_entrada"]
        valor_unitario = float(request.form["valor_unitario"])

        db.inserir_estoque(produto_id, fornecedor_id, marca, quantidade, data_entrada, valor_unitario)
        return render_template("estoque/estoque_cadastro_sucesso_modal.html")

    return render_template("estoque/estoque_cadastro.html", produtos=produtos, fornecedores=fornecedores)


@app.route("/estoque_lista")
def estoque_lista():
    """Lista todos os registros do estoque."""
    lista = db.listar_estoque()
    return render_template("estoque/estoque_lista.html", estoque=lista)


@app.route("/estoque_editar/<int:id>", methods=["GET", "POST"])
def estoque_editar(id):
    conn = db.conectar()
    cursor = conn.cursor()

    # Busca dados da entrada específica
    cursor.execute("""
        SELECT id, produto_id, fornecedor_id, marca, quantidade, data_entrada, valor_unitario
        FROM estoque
        WHERE id = %s
    """, (id,))
    estoque = cursor.fetchone()

    # Busca listas para os <select>
    cursor.execute("SELECT id, nome FROM produtos ORDER BY nome ASC")
    produtos = cursor.fetchall()
    cursor.execute("SELECT id, nome FROM fornecedores ORDER BY nome ASC")
    fornecedores = cursor.fetchall()
    conn.close()

    if request.method == "POST":
        produto_id = request.form["produto_id"]
        fornecedor_id = request.form["fornecedor_id"]
        marca = request.form["marca"]
        quantidade = int(request.form["quantidade"])
        data_entrada = request.form["data_entrada"]
        valor_unitario = float(request.form["valor_unitario"])

        db.atualizar_estoque(id, produto_id, fornecedor_id, marca, quantidade, data_entrada, valor_unitario)

        # Busca nome do produto para exibir no modal
        produto_nome = next((p[1] for p in produtos if str(p[0]) == str(produto_id)), "Produto")
        return render_template("estoque/estoque_editar_sucesso_modal.html", produto_nome=produto_nome)

    return render_template("estoque/estoque_editar.html", estoque=estoque, produtos=produtos, fornecedores=fornecedores)


@app.route("/estoque_excluir/<int:id>")
def estoque_excluir(id):
    db.excluir_estoque(id)
    return render_template("estoque/estoque_excluir_sucesso_modal.html")


# =======================
# FUNCIONÁRIOS
# =======================

@app.route("/funcionario_cadastro", methods=["GET", "POST"])
def funcionario_cadastro():
    if request.method == "POST":
        nome = request.form["nome"]
        cargo = request.form["cargo"]
        email = request.form["email"]
        telefone = request.form["telefone"]
        salario = float(request.form["salario"])

        db.inserir_funcionario(nome, cargo, email, telefone, salario)
        return render_template("funcionario/funcionario_cadastro_sucesso_modal.html", nome=nome)

    return render_template("funcionario/funcionario_cadastro.html")


@app.route("/funcionario_lista")
def funcionario_lista():
    lista = db.listar_funcionarios()
    return render_template("funcionario/funcionario_lista.html", funcionarios=lista)


@app.route("/funcionario_editar/<int:id>", methods=["GET", "POST"])
def funcionario_editar(id):
    conn = db.conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, cargo, email, telefone, salario FROM funcionarios WHERE id = %s", (id,))
    funcionario = cursor.fetchone()
    conn.close()

    if request.method == "POST":
        nome = request.form["nome"]
        cargo = request.form["cargo"]
        email = request.form["email"]
        telefone = request.form["telefone"]
        salario = float(request.form["salario"])

        db.atualizar_funcionario(id, nome, cargo, email, telefone, salario)
        return render_template("funcionario/funcionario_editar_sucesso_modal.html", nome=nome)

    return render_template("funcionario/funcionario_editar.html", funcionario=funcionario)


@app.route("/funcionario_excluir/<int:id>")
def funcionario_excluir(id):
    db.excluir_funcionario(id)
    return render_template("funcionario/funcionario_excluir_sucesso_modal.html")


# =======================
# 🔹 Função auxiliar de validação
# =======================
def validar_horario(hora_agenda):
    """
    Garante que o horário escolhido seja múltiplo de 30 minutos.
    Exemplo válido: 07:00, 07:30, 08:00, 08:30...
    """
    try:
        hora = datetime.strptime(hora_agenda, "%H:%M")
        return hora.minute in (0, 30)
    except ValueError:
        return False


# =======================
# 🔹 CADASTRAR AGENDAMENTO
# =======================
@app.route("/agenda_cadastro", methods=["GET", "POST"])
def agenda_cadastro():
    conn = db.conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome FROM funcionarios ORDER BY nome ASC")
    funcionarios = cursor.fetchall()
    cursor.execute("SELECT id, nome, preco FROM servicos ORDER BY nome ASC")
    servicos = cursor.fetchall()
    cursor.execute("SELECT id, nome, sobrenome FROM clientes ORDER BY nome ASC")
    clientes = cursor.fetchall()
    conn.close()

    if request.method == "POST":
        funcionario_id = request.form["funcionario_id"]
        servico_id = request.form["servico_id"]
        cliente_id = request.form["cliente_id"] or None
        data_agenda = request.form["data_agenda"]
        hora_agenda = request.form["hora_agenda"]
        observacao = request.form.get("observacao")

        # 🔸 Valida se o horário é múltiplo de 30 minutos
        if not validar_horario(hora_agenda):
            return "⛔ Horário inválido. Os agendamentos devem ser feitos a cada 30 minutos.", 400

        # 🔸 Valida se já existe agendamento no mesmo horário
        if db.verificar_horario_ocupado(funcionario_id, data_agenda, hora_agenda):
            return render_template(
                "agenda/agenda_horario_ocupado_modal.html",
                hora=hora_agenda
            )

        # 🔸 Caso tudo certo, insere o agendamento
        db.inserir_agendamento(funcionario_id, servico_id, cliente_id, data_agenda, hora_agenda, observacao)
        return render_template("agenda/agenda_cadastro_sucesso_modal.html")

    return render_template("agenda/agenda_cadastro.html",
                           funcionarios=funcionarios,
                           servicos=servicos,
                           clientes=clientes)



# =======================
# 🔹 LISTAR AGENDAMENTOS
# =======================
@app.route("/agenda_lista")
def agenda_lista():
    lista = db.listar_agendamentos()
    return render_template("agenda/agenda_lista.html", agenda=lista)


# =======================
# 🔹 EDITAR AGENDAMENTO
# =======================
@app.route("/agenda_editar/<int:id>", methods=["GET", "POST"])
def agenda_editar(id):
    # Carrega listas
    conn = db.conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome FROM funcionarios ORDER BY nome ASC")
    funcionarios = cursor.fetchall()
    cursor.execute("SELECT id, nome FROM servicos ORDER BY nome ASC")
    servicos = cursor.fetchall()
    cursor.execute("SELECT id, nome, sobrenome FROM clientes ORDER BY nome ASC")
    clientes = cursor.fetchall()
    conn.close()

    # Busca dados do agendamento atual
    agendamento = db.buscar_agendamento(id)

    if request.method == "POST":
        funcionario_id = request.form["funcionario_id"]
        servico_id = request.form["servico_id"]
        cliente_id = request.form["cliente_id"] or None
        data_agenda = request.form["data_agenda"]
        hora_agenda = request.form["hora_agenda"]
        observacao = request.form.get("observacao")

        # 🔸 Valida horário (somente múltiplos de 30 min)
        if not validar_horario(hora_agenda):
            return "⛔ Horário inválido. Os agendamentos devem ser feitos a cada 30 minutos.", 400

        # Atualiza no banco
        db.atualizar_agendamento(id, funcionario_id, servico_id, cliente_id, data_agenda, hora_agenda, observacao)

        # Exibe modal de sucesso
        return render_template("agenda/agenda_editar_sucesso_modal.html")

    # Renderiza o formulário de edição
    return render_template(
        "agenda/agenda_editar.html",
        agendamento=agendamento,
        funcionarios=funcionarios,
        servicos=servicos,
        clientes=clientes
    )


# =======================
# 🔹 EXCLUIR AGENDAMENTO
# =======================
@app.route("/agenda_excluir/<int:id>")
def agenda_excluir(id):
    db.excluir_agendamento(id)
    return render_template("agenda/agenda_excluir_sucesso_modal.html")


@app.route("/horarios_disponiveis")
def horarios_disponiveis():
    funcionario_id = request.args.get("funcionario_id")
    data_agenda = request.args.get("data_agenda")

    if not funcionario_id or not data_agenda:
        return jsonify([])

    # horários padrão do expediente
    todos_horarios = [
        "07:00","07:30","08:00","08:30","09:00","09:30",
        "10:00","10:30","11:00","11:30","12:00","12:30",
        "13:00","13:30","14:00","14:30","15:00","15:30",
        "16:00","16:30","17:00","17:30","18:00","18:30","19:00"
    ]

    # busca horários já ocupados no banco
    conn = db.conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT hora_agenda FROM agenda
        WHERE funcionario_id = %s AND data_agenda = %s
    """, (funcionario_id, data_agenda))
    ocupados = [h[0].strftime("%H:%M") for h in cursor.fetchall()]
    conn.close()

    # filtra os disponíveis
    livres = [h for h in todos_horarios if h not in ocupados]
    return jsonify(livres)


# =======================
# MAIN
# =======================
if __name__ == "__main__":
    app.run(debug=True)
