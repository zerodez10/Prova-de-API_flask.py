from flask import Flask, request, render_template
app = Flask(__name__)
@app.route("/")
def index():
    return render_template("index.html")

@app.route('/soma/<int:valor1>/<int:valor2>')
def soma(valor1, valor2):
       resultado = valor1 + valor2
       return f'<h1>A soma dos números {valor1} e {valor2} = {resultado}<h1>'

@app.route('/subtrair/int=valor1>/int=valor2>')
def subtrair(valor1, valor2):
      resultado = valor1 - valor2
      return f'<h1>A subtração dos números {valor1} e {valor2} = {resultado}<h1>'

@app.route('/multiplicar/int=valor1/int=valor2>')
def multiplicar(valor1, valor2):
       resultado = valor1 * valor2
       return f'<h1>A multiplicação dos números {valor1} e {valor2} = {resultado}<h1>'

@app.route('/divisão/int:valor1/int:valor2>')
def divisão(valor1, valor2):
       resultado = valor1 / valor2
       if valor2 == 0:
          return f'<h1>Impossivel dividir por zero<h1>'
       else:
          return f'<h1>A Divisão dos números {valor1} e {valor2} = {resultado}<h1>'
       
if __name__ == "__main__":
    app.run(debug=True)
