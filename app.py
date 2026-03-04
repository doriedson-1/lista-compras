from flask import Flask, render_template, request, redirect, url_for, jsonify
import sqlite3
import os
from datetime import date

app = Flask(__name__)
DB_PATH = os.path.join(os.path.dirname(__file__), 'lista.db')

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """
    Inicializa o banco de dados criando as tabelas necessárias.
    """
    
    with get_db() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS lista (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                produto TEXT NOT NULL,
                quantidade INTEGER NOT NULL,
                categoria TEXT NOT NULL,
                data TEXT NOT NULL,
                criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.execute('''
            CREATE TABLE IF NOT EXISTS historico (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                produto TEXT NOT NULL,
                quantidade INTEGER NOT NULL,
                categoria TEXT NOT NULL,
                data TEXT NOT NULL,
                removido_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()

@app.route('/')
def index():
    with get_db() as conn:
        lista = conn.execute('SELECT * FROM lista ORDER BY criado_em DESC').fetchall()
        historico = conn.execute('SELECT * FROM historico ORDER BY removido_em DESC').fetchall()
    return render_template('index.html', lista=lista, historico=historico, hoje=date.today().isoformat())

@app.route('/adicionar', methods=['POST'])
def adicionar():
    produto = request.form.get('produto', '').strip()
    quantidade = int(request.form.get('quantidade', 1))
    categoria = request.form.get('categoria', 'Outros')
    data = request.form.get('data', date.today().isoformat())

    if produto:
        with get_db() as conn:
            conn.execute(
                'INSERT INTO lista (produto, quantidade, categoria, data) VALUES (?, ?, ?, ?)',
                (produto, quantidade, categoria, data)
            )
            conn.commit()
    return redirect(url_for('index'))

@app.route('/remover/<int:item_id>', methods=['POST'])
def remover(item_id):
    with get_db() as conn:
        item = conn.execute('SELECT * FROM lista WHERE id = ?', (item_id,)).fetchone()
        if item:
            conn.execute(
                'INSERT INTO historico (produto, quantidade, categoria, data) VALUES (?, ?, ?, ?)',
                (item['produto'], item['quantidade'], item['categoria'], item['data'])
            )
            conn.execute('DELETE FROM lista WHERE id = ?', (item_id,))
            conn.commit()
    return redirect(url_for('index'))

@app.route('/limpar-lista', methods=['POST'])
def limpar_lista():
    with get_db() as conn:
        itens = conn.execute('SELECT * FROM lista').fetchall()
        for item in itens:
            conn.execute(
                'INSERT INTO historico (produto, quantidade, categoria, data) VALUES (?, ?, ?, ?)',
                (item['produto'], item['quantidade'], item['categoria'], item['data'])
            )
        conn.execute('DELETE FROM lista')
        conn.commit()
    return redirect(url_for('index'))

@app.route('/limpar-historico', methods=['POST'])
def limpar_historico():
    with get_db() as conn:
        conn.execute('DELETE FROM historico')
        conn.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=False)
