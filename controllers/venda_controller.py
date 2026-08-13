from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.produto_model import ProdutoModel
from models.vendas_model import VendaModel

venda_bp = Blueprint('vendas', __name__, url_prefix='/vendas')

@venda_bp.route('/')
def index():
    vendas = VendaModel.listar_todas()
    produtos = ProdutoModel.listar_todos()
    return render_template('vendas/index.html', vendas=vendas, produtos=produtos)

@venda_bp.route('/registrar', methods=['POST'])
def registrar():
    produto_id = request.form.get('produto_id')
    quantidade = request.form.get('quantidade', type=int)

    if produto_id and quantidade and quantidade > 0:
        sucesso, mensagem = VendaModel.registrar_venda(produto_id, quantidade)
        if sucesso:
            flash(mensagem, "sucesso")
        else:
            flash(mensagem, "erro")
    else:
        flash("Selecione um produto e uma quantidade válida!", "erro")

    return redirect(url_for('vendas.index'))