from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def homepage():
    return render_template('homepage.html')

@app.route('/registro')
def registro():
    return render_template('registro.html')

@app.route('/diagnostico')
def diagnostico():
    return render_template('/diagnostico.html')

@app.route('/tratamento')
def tratamento():
    return render_template('tratamento.html')

if __name__ == '__main__':
    app.run(debug=True)