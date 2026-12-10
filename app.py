from flask import Flask, render_template, request, redirect, url_for
import database as db

app = Flask(__name__)


def converter_nota(valor):
    texto = valor.strip().replace(",", ".")
    try:
        nota = float(texto)
    except ValueError:
        return None
    if 0 <= nota <= 10:
        return nota
    return None


@app.route("/")
def index():
    termo = request.args.get("q", "").strip()

    if termo:
        games = db.pesquisar(termo)
    else:
        games = db.listar_todos()

    return render_template("index.html", games=games, termo=termo)


@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":
        nome = request.form["nome"].strip()
        genero = request.form["genero"].strip()
        plataforma = request.form["plataforma"].strip()
        nota = converter_nota(request.form["nota"])

        if nome and genero and plataforma and nota is not None:
            db.inserir(nome, genero, plataforma, nota)
            return redirect(url_for("index"))

    return render_template("cadastro.html")


@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    game = db.buscar_por_id(id)
    if game is None:
        return redirect(url_for("index"))

    if request.method == "POST":
        nome = request.form["nome"].strip()
        genero = request.form["genero"].strip()
        plataforma = request.form["plataforma"].strip()
        nota = converter_nota(request.form["nota"])

        if nome and genero and plataforma and nota is not None:
            db.atualizar(id, nome, genero, plataforma, nota)
            return redirect(url_for("index"))

    return render_template("editar.html", game=game)


if __name__ == "__main__":
    app.run(debug=True)