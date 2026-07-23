import psycopg2
from werkzeug.security import generate_password_hash

try:
    conn = psycopg2.connect(host='localhost', database='biblioteca_musical', user='postgres', password='skynet217')
    cur = conn.cursor()

    nome = 'dorival'
    email = 'dorival.code@gmail.com'
    senha_protegida = generate_password_hash('217dorival')

    cur.execute('INSERT INTO usuarios (nome, email, senha) VALUES (%s, %s, %s);', (nome, email, senha_protegida))
    conn.commit()

    cur.close()
    conn.close()
    print('Usuário cadastrado com sucesso! Email: dorival.code@gmail.com | Senha: 217dorival')
except Exception as e:
    print("Erro ao cadastrar:", e)

