import sqlite3

# Banco de dados temporário para testes
conexao = sqlite3.connect(":memory:")
cursor = conexao.cursor()

# Criando uma tabela de usuários
cursor.execute("""
CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY,
    usuario TEXT,
    senha TEXT
)
""")

# Usuário fictício para o laboratório
cursor.execute(
    "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
    ("admin", "123456")
)

conexao.commit()

print("=== SISTEMA DE LOGIN ===")

usuario = input("Digite seu usuário: ")
senha = input("Digite sua senha: ")

# Consulta segura utilizando parâmetros
query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"

cursor.execute(query, (usuario, senha))
resultado = cursor.fetchone()

if resultado:
    print("Login realizado com sucesso!")
else:
    print("Usuário ou senha incorretos!")

conexao.close()