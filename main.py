from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return "<h1>Hello World!!!</h1>"

@app.route("/curso")
def curso():
    return "<h1>Técnico em Desenvolvimento de Sistemas</h1>"

pira = {
    "Nome da cidade": "Piracicaba",
    "Idade da cidade": "258",
    "Ano de fundação": "1768",
    "Habitantes": "440.000",
    "Estado": "São Paulo"
}

@app.route("/cidade")
def cidade():
    return pira

if __name__ == "__main__":
    app.run(debug = True)
