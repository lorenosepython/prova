rom flask import Flask, request, render_template

app = Flask(__name__)

# Página inicial explicando como usar
@app.route("/")
def index():
    return render_template("index.html")

#Primeira Rota é soma
@app.route("/soma")
def soma():
    v1 = float(request.args.get("valor1", 6))
    v2 = float(request.args.get("valor2", 5))
    return {"resultado": v1 + v2}

# Segunda é subtrair 
@app.route("/subtrair")
def subtrair():
    v3 = float(request.args.get("valor3", 5))
    v4 = float(request.args.get("valor4", 10))
    return {"resultado": v3 - v4}

# Terceira é multiplicar
@app.route("/multiplicar")
def multiplicar():
    v5 = float(request.args.get("valor5", 5))
    v6 = float(request.args.get("valor6", 2))
    return {"resultado": v5*v6}


# Terceira é dividir 
@app.route("/dividir")
def dividir():
    v7 = float(request.args.get("valor7", 8))
    v8 = float(request.args.get("valor8", 2))
    return {"resultado": v7//v8}


# 🚨🚨🚨🚨🚨🚨🚨🚨🚨 Não mexa aqui, pois isso que executa o arquivo 🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨
if __name__ == "__main__":
    app.run(debug=True)


