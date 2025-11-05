# -*- coding: utf-8 -*-
import psycopg2

# Configuração da conexão com PostgreSQL
DB_CONFIG = {
    "dbname": "postgres",
    "user": "postgres",        # altere se seu usuário for diferente
    "password": "123456",      # coloque sua senha
    "host": "localhost",
    "port": "5432"
}


def conectar():
    """Cria a conexão com o banco de dados."""
    return psycopg2.connect(**DB_CONFIG)


def init_db():
    """Inicializa todas as tabelas necessárias no banco de dados."""
    conn = conectar()
    cursor = conn.cursor()

    # 🔹 Clientes
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS clientes (
        id SERIAL PRIMARY KEY,
        nome TEXT NOT NULL,
        sobrenome TEXT NOT NULL,
        email TEXT NOT NULL,
        telefone TEXT,
        endereco TEXT
    )
    """)

    # 🔹 Produtos
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
        id SERIAL PRIMARY KEY,
        nome TEXT NOT NULL,
        descricao TEXT,
        preco REAL NOT NULL
    )
    """)

    # 🔹 Serviços
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS servicos (
        id SERIAL PRIMARY KEY,
        nome TEXT NOT NULL,
        descricao TEXT,
        preco REAL NOT NULL
    )
    """)

    # 🔹 Vendas
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vendas (
        id SERIAL PRIMARY KEY,
        data_venda DATE NOT NULL,
        cliente_id INTEGER NOT NULL REFERENCES clientes(id),
        valor_total REAL DEFAULT 0
    )
    """)

    # 🔹 Itens de produtos na venda
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS venda_produtos (
        id SERIAL PRIMARY KEY,
        venda_id INTEGER NOT NULL REFERENCES vendas(id) ON DELETE CASCADE,
        produto_id INTEGER NOT NULL REFERENCES produtos(id),
        quantidade INTEGER NOT NULL,
        valor_unitario REAL NOT NULL
    )
    """)

    # 🔹 Itens de serviços na venda
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS venda_servicos (
        id SERIAL PRIMARY KEY,
        venda_id INTEGER NOT NULL REFERENCES vendas(id) ON DELETE CASCADE,
        servico_id INTEGER NOT NULL REFERENCES servicos(id),
        quantidade INTEGER NOT NULL,
        valor_unitario REAL NOT NULL
    )
    """)

    # 🔹 Fornecedores
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS fornecedores (
        id SERIAL PRIMARY KEY,
        nome TEXT NOT NULL,
        email TEXT,
        telefone TEXT,
        endereco TEXT
    )
    """)

    # 🔹 Estoque
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS estoque (
        id SERIAL PRIMARY KEY,
        produto_id INTEGER NOT NULL REFERENCES produtos(id),
        fornecedor_id INTEGER REFERENCES fornecedores(id),
        marca TEXT,
        quantidade INTEGER NOT NULL,
        data_entrada DATE NOT NULL,
        valor_unitario REAL NOT NULL
    )
    """)

    # 🔹 FUNCIONÁRIOS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS funcionarios (
        id SERIAL PRIMARY KEY,
        nome TEXT NOT NULL,
        cargo TEXT NOT NULL,
        email TEXT,
        telefone TEXT,
        salario NUMERIC(12,2) NOT NULL DEFAULT 0
    )
    """)

    # 🔹 AGENDA
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS agenda (
        id SERIAL PRIMARY KEY,
        funcionario_id INTEGER NOT NULL REFERENCES funcionarios(id),
        servico_id INTEGER NOT NULL REFERENCES servicos(id),
        cliente_id INTEGER REFERENCES clientes(id),
        data_agenda DATE NOT NULL,
        hora_agenda TIME NOT NULL,
        observacao TEXT
    )
    """)



    conn.commit()
    conn.close()


# ========== CLIENTES ==========
def inserir_cliente(nome, sobrenome, email, telefone, endereco):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO clientes (nome, sobrenome, email, telefone, endereco)
        VALUES (%s, %s, %s, %s, %s)
    """, (nome, sobrenome, email, telefone, endereco))
    conn.commit()
    conn.close()


def listar_clientes():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, sobrenome, email, telefone, endereco FROM clientes")
    dados = cursor.fetchall()
    conn.close()
    return dados


def editar_cliente(id, nome, sobrenome, email, telefone, endereco):
    """Atualiza os dados de um cliente existente"""
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE clientes
        SET nome = %s,
            sobrenome = %s,
            email = %s,
            telefone = %s,
            endereco = %s
        WHERE id = %s
    """, (nome, sobrenome, email, telefone, endereco, id))
    conn.commit()
    conn.close()



# ========== PRODUTOS ==========
def inserir_produto(nome, descricao, preco):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO produtos (nome, descricao, preco)
        VALUES (%s, %s, %s)
    """, (nome, descricao, preco))
    conn.commit()
    conn.close()


def listar_produtos():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, descricao, preco FROM produtos ORDER BY id ASC")
    dados = cursor.fetchall()
    conn.close()
    return dados


def editar_produto(id, nome, descricao, preco):
    """Atualiza os dados de um produto existente"""
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE produtos
        SET nome = %s,
            descricao = %s,
            preco = %s
        WHERE id = %s
    """, (nome, descricao, preco, id))

    conn.commit()
    conn.close()



# ========== SERVIÇOS ==========

def inserir_servico(nome, descricao, preco):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO servicos (nome, descricao, preco)
        VALUES (%s, %s, %s)
    """, (nome, descricao, preco))
    conn.commit()
    conn.close()


def listar_servicos():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, descricao, preco FROM servicos")
    dados = cursor.fetchall()
    conn.close()
    return dados


def editar_servico(id, nome, descricao, preco):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE servicos
        SET nome = %s,
            descricao = %s,
            preco = %s
        WHERE id = %s
    """, (nome, descricao, preco, id))
    conn.commit()
    conn.close()



# ========== VENDAS ==========

def listar_vendas():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT 
            v.id,
            v.data_venda,
            c.nome || ' ' || c.sobrenome AS cliente,
            v.valor_total
        FROM vendas v
        JOIN clientes c ON v.cliente_id = c.id
        ORDER BY v.data_venda DESC
    """)
    dados = cursor.fetchall()
    conn.close()
    return dados


def registrar_venda(data_venda, cliente_id, produtos, servicos):
    valor_total = 0
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO vendas (data_venda, cliente_id, valor_total)
        VALUES (%s, %s, %s)
        RETURNING id
    """, (data_venda, cliente_id, 0))
    venda_id = cursor.fetchone()[0]

    for p in produtos:
        subtotal = p["quantidade"] * p["preco"]
        valor_total += subtotal
        cursor.execute("""
            INSERT INTO venda_produtos (venda_id, produto_id, quantidade, valor_unitario)
            VALUES (%s, %s, %s, %s)
        """, (venda_id, p["id"], p["quantidade"], p["preco"]))

    for s in servicos:
        subtotal = s["quantidade"] * s["preco"]
        valor_total += subtotal
        cursor.execute("""
            INSERT INTO venda_servicos (venda_id, servico_id, quantidade, valor_unitario)
            VALUES (%s, %s, %s, %s)
        """, (venda_id, s["id"], s["quantidade"], s["preco"]))

    cursor.execute("UPDATE vendas SET valor_total = %s WHERE id = %s", (valor_total, venda_id))
    conn.commit()
    conn.close()


# ========== FORNECEDORES ==========

def inserir_fornecedor(nome, email, telefone, endereco):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO fornecedores (nome, email, telefone, endereco)
        VALUES (%s, %s, %s, %s)
    """, (nome, email, telefone, endereco))
    conn.commit()
    conn.close()


def listar_fornecedores():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, email, telefone, endereco FROM fornecedores ORDER BY nome ASC")
    dados = cursor.fetchall()
    conn.close()
    return dados


# ========== ESTOQUE ==========


def inserir_estoque(produto_id, fornecedor_id, marca, quantidade, data_entrada, valor_unitario):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO estoque (produto_id, fornecedor_id, marca, quantidade, data_entrada, valor_unitario)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (produto_id, fornecedor_id, marca, quantidade, data_entrada, valor_unitario))
    conn.commit()
    conn.close()


def listar_estoque():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT 
            e.id,
            p.nome AS produto,
            f.nome AS fornecedor,
            e.marca,
            e.quantidade,
            e.data_entrada,
            e.valor_unitario
        FROM estoque e
        JOIN produtos p ON e.produto_id = p.id
        LEFT JOIN fornecedores f ON e.fornecedor_id = f.id
        ORDER BY e.data_entrada DESC
    """)
    dados = cursor.fetchall()
    conn.close()
    return dados


def atualizar_estoque(id, produto_id, fornecedor_id, marca, quantidade, data_entrada, valor_unitario):
    """Atualiza uma entrada de estoque existente."""
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE estoque
        SET produto_id = %s,
            fornecedor_id = %s,
            marca = %s,
            quantidade = %s,
            data_entrada = %s,
            valor_unitario = %s
        WHERE id = %s
    """, (produto_id, fornecedor_id, marca, quantidade, data_entrada, valor_unitario, id))
    conn.commit()
    conn.close()


def excluir_estoque(id):
    """Exclui uma entrada de estoque."""
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM estoque WHERE id = %s", (id,))
    conn.commit()
    conn.close()



    # ========== FUNCIONÁRIOS ==========

def inserir_funcionario(nome, cargo, email, telefone, salario):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO funcionarios (nome, cargo, email, telefone, salario)
        VALUES (%s, %s, %s, %s, %s)
    """, (nome, cargo, email, telefone, salario))
    conn.commit()
    conn.close()


def listar_funcionarios():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, nome, cargo, email, telefone, salario
        FROM funcionarios
        ORDER BY nome ASC
    """)
    dados = cursor.fetchall()
    conn.close()
    return dados


def atualizar_funcionario(id, nome, cargo, email, telefone, salario):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE funcionarios
        SET nome = %s,
            cargo = %s,
            email = %s,
            telefone = %s,
            salario = %s
        WHERE id = %s
    """, (nome, cargo, email, telefone, salario, id))
    conn.commit()
    conn.close()


def excluir_funcionario(id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM funcionarios WHERE id = %s", (id,))
    conn.commit()
    conn.close()


# =======================
# 🔹 INSERIR AGENDAMENTO
# =======================
def inserir_agendamento(funcionario_id, servico_id, cliente_id, data_agenda, hora_agenda, observacao=None):
    """
    Insere um novo agendamento na tabela 'agenda'.
    """
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO agenda (funcionario_id, servico_id, cliente_id, data_agenda, hora_agenda, observacao)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (funcionario_id, servico_id, cliente_id, data_agenda, hora_agenda, observacao))
    conn.commit()
    conn.close()


# =======================
# 🔹 LISTAR AGENDAMENTOS
# =======================
def listar_agendamentos():
    """
    Retorna todos os agendamentos cadastrados, com os nomes relacionados.
    """
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT 
            a.id,
            f.nome AS funcionario,
            s.nome AS servico,
            COALESCE(c.nome || ' ' || c.sobrenome, '-') AS cliente,
            a.data_agenda,
            a.hora_agenda,
            a.observacao
        FROM agenda a
        JOIN funcionarios f ON a.funcionario_id = f.id
        JOIN servicos s ON a.servico_id = s.id
        LEFT JOIN clientes c ON a.cliente_id = c.id
        ORDER BY a.data_agenda, a.hora_agenda
    """)
    dados = cursor.fetchall()
    conn.close()
    return dados


# =======================
# 🔹 BUSCAR AGENDAMENTO
# =======================
def buscar_agendamento(id):
    """
    Retorna um único agendamento com base no ID informado.
    """
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, funcionario_id, servico_id, cliente_id, data_agenda, hora_agenda, observacao
        FROM agenda
        WHERE id = %s
    """, (id,))
    dado = cursor.fetchone()
    conn.close()
    return dado


# =======================
# 🔹 ATUALIZAR AGENDAMENTO
# =======================
def atualizar_agendamento(id, funcionario_id, servico_id, cliente_id, data_agenda, hora_agenda, observacao):
    """
    Atualiza um agendamento existente.
    """
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE agenda
        SET funcionario_id = %s,
            servico_id = %s,
            cliente_id = %s,
            data_agenda = %s,
            hora_agenda = %s,
            observacao = %s
        WHERE id = %s
    """, (funcionario_id, servico_id, cliente_id, data_agenda, hora_agenda, observacao, id))
    conn.commit()
    conn.close()


# =======================
# 🔹 EXCLUIR AGENDAMENTO
# =======================
def excluir_agendamento(id):
    """
    Exclui um agendamento da tabela 'agenda'.
    """
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM agenda WHERE id = %s", (id,))
    conn.commit()
    conn.close()


# =======================
# 🔹 VERIFICAR HORÁRIO OCUPADO
# =======================
def verificar_horario_ocupado(funcionario_id, data_agenda, hora_agenda):
    """
    Verifica se o funcionário já possui um agendamento nesse horário e data.
    Retorna True se o horário estiver ocupado.
    """
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT COUNT(*) 
        FROM agenda 
        WHERE funcionario_id = %s
        AND data_agenda = %s
        AND hora_agenda = %s
    """, (funcionario_id, data_agenda, hora_agenda))
    ocupado = cursor.fetchone()[0] > 0
    conn.close()
    return ocupado
