from flask import Flask, redirect, url_for
from controllers.categoria_controller import categoria_bp
from controllers.produto_controller import produto_bp
from controllers.venda_controller import venda_bp

app = Flask(__name__)
app.secret_key = 'chave_secreta_gestao_estoque'

app.register_blueprint(categoria_bp)
app.register_blueprint(produto_bp)
app.register_blueprint(venda_bp)

@app.route('/')
def home():
    # Redireciona a tela inicial direto para a listagem de categorias
    return redirect(url_for('categorias.index'))
  

if __name__ == '__main__':
    app.run(debug=True)