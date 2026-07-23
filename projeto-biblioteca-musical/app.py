from flask import Flask, render_template, request, send_from_directory
import psycopg2
from werkzeug.security import check_password_hash
import os

app = Flask(__name__)

# Conexão com o banco PostgreSQL
def obter_conexao():
    return psycopg2.connect(
        host='localhost',
        database='biblioteca_musical',
        user='postgres',
        password='skynet217'
    )

@app.route('/')
def pagina_login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def fazer_login():
    email = request.form['email']
    senha_digitada = request.form['senha']

    try:
        conn = obter_conexao()
        cur = conn.cursor()
        
        # 1. Autentica o usuário
        cur.execute('SELECT senha FROM usuarios WHERE email = %s', (email,))
        usuario = cur.fetchone()

        if usuario and check_password_hash(usuario[0], senha_digitada):
            # 2. Busca as partituras relacionando com 'musicas' e 'artistas'
            sql_consulta = """
                SELECT 
                    p.id, 
                    m.titulo, 
                    COALESCE(a.nome, 'Desconhecido') AS artista, 
                    p.instrumento,
                    p.caminho_arquivo
                FROM partituras p
                JOIN musicas m ON p.musica_id = m.id
                LEFT JOIN musica_artista ma ON m.id = ma.musica_id
                LEFT JOIN artistas a ON ma.artista_id = a.id
                ORDER BY p.id;
            """
            cur.execute(sql_consulta)
            lista_partituras = cur.fetchall()

            cur.close()
            conn.close()

            return render_template('dashboard.html', email=email, partituras=lista_partituras)
        else:
            cur.close()
            conn.close()
            return "<h1>Erro: E-mail ou senha incorretos.</h1>"

    except Exception as e:
        return f"<h1>Erro no servidor ou banco: {e}</h1>"

# Rota para abrir o PDF da partitura no navegador
@app.route('/ver_pdf/<int:partitura_id>')
def ver_pdf(partitura_id):
    try:
        conn = obter_conexao()
        cur = conn.cursor()
        cur.execute('SELECT caminho_arquivo FROM partituras WHERE id = %s', (partitura_id,))
        resultado = cur.fetchone()
        cur.close()
        conn.close()

        if resultado:
            caminho_completo = resultado[0]
            
            # Se o arquivo existir no caminho do computador, envia para o navegador
            if os.path.exists(caminho_completo):
                pasta = os.path.dirname(caminho_completo)
                nome_arquivo = os.path.basename(caminho_completo)
                return send_from_directory(pasta, nome_arquivo)
            else:
                return f"<h1>Arquivo PDF não encontrado no caminho: {caminho_completo}</h1>", 404
        else:
            return "Partitura não encontrada", 404
    except Exception as e:
        return f"Erro ao carregar PDF: {e}"

if __name__ == '__main__':
    app.run(debug=True)










                             
