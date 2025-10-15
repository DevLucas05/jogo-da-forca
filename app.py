import random
from flask import Flask, render_template, request, session, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'supersecretkey'

# -------------------------------------------------------
# Função: sortear_palavra()
# Descrição: Retorna uma palavra aleatória de uma lista.
# -------------------------------------------------------
def sortear_palavra():
    palavras = [
        "computador", "programacao", "python", "universidade", "teclado", "monitor",
        "internet", "engenharia", "codigo", "software", "hardware", "processador",
        "sistema", "algoritmo", "variavel", "funcao", "estrutura", "objeto",
        "classe", "modulo", "condicao", "repeticao", "projeto", "debug",
        "biblioteca", "terminal", "janela", "rede", "dicionario", "string"
    ]
    return random.choice(palavras)

# -------------------------------------------------------
# Função: criar_mascara(palavra)
# Descrição: Cria uma máscara inicial com "-" no lugar das letras.
# -------------------------------------------------------
def criar_mascara(palavra):
    return ["-" for _ in palavra]

# -------------------------------------------------------
# Função: atualizar_mascara(palavra, mascara, letra)
# Descrição: Atualiza a máscara revelando todas as ocorrências da letra.
# -------------------------------------------------------
def atualizar_mascara(palavra, mascara, letra):
    for i in range(len(palavra)):
        if palavra[i] == letra:
            mascara[i] = letra
    return mascara

# -------------------------------------------------------
# Função: verificar_vitoria(mascara)
# Descrição: Retorna True se o jogador já descobriu todas as letras.
# -------------------------------------------------------
def verificar_vitoria(mascara):
    return "-" not in mascara

@app.route('/')
def index():
    session.clear()
    palavra = sortear_palavra()
    session['palavra'] = palavra
    session['mascara'] = criar_mascara(palavra)
    session['chances'] = 8
    session['letras_tentadas'] = []
    return redirect(url_for('jogar'))

@app.route('/jogar', methods=['GET', 'POST'])
def jogar():
    if 'palavra' not in session:
        return redirect(url_for('index'))

    if request.method == 'POST':
        letra = request.form['letra'].lower()

        if len(letra) != 1 or not letra.isalpha():
            flash("❌ Digite apenas UMA letra válida.")
        elif letra in session['letras_tentadas']:
            flash("⚠️ Você já tentou essa letra!")
        else:
            session['letras_tentadas'].append(letra)
            if letra in session['palavra']:
                flash("✅ Boa! A letra existe na palavra.")
                session['mascara'] = atualizar_mascara(session['palavra'], session['mascara'], letra)
            else:
                flash("❌ Letra incorreta!")
                session['chances'] -= 1

    vitoria = verificar_vitoria(session['mascara'])
    derrota = session['chances'] <= 0

    return render_template('index.html',
                             mascara=session['mascara'],
                             chances=session['chances'],
                             letras_tentadas=session['letras_tentadas'],
                             vitoria=vitoria,
                             derrota=derrota,
                             palavra=session['palavra'])

if __name__ == '__main__':
    app.run(debug=True)