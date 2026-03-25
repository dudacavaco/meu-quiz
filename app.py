from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    resultado = ""

    if request.method == "POST":
        resposta = request.form.get("pergunta")
        if resposta == "certo":
            resultado = "Acertou! 🎉"
        else:
            resultado = "Errou 😢"

    return render_template("index.html", resultado=resultado)

if __name__ == "__main__":
    app.run()