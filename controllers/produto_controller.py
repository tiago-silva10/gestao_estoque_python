from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.produto_model import ProdutoModel
from models.categoria_model import CategoriaModel

produto_bp = Blueprint('produtos', __name__, url_prefix='/produtos')

@produto_bp.route('/')
def index():
    produtos = ProdutoModel.listar_todos()
    categorias = CategoriaModel.listar_todas() #precisa fazer o select na tabela categorias também
    return render_template('produtos/index.html', produtos=produtos, categorias=categorias)

@produto_bp.route('/criar', methods=['POST'])
def criar():
    # aqui ele vai pegar o que foi preenchido na view pelo usuario
    nome = request.form.get('nome')
    preco = request.form.get('preco')
    quantidade = request.form.get('quantidade_estoque')
    categoria_id = request.form.get('categoria_id')

    #aqui ele vai fazer a execução do SQL
    ProdutoModel.criar(nome, preco, quantidade, categoria_id)

    #retorna a view
    return redirect(url_for('produtos.index'))

@produto_bp.route('/editar/<int:id_produto>', methods=['GET', 'POST'])
def editar(id_produto):
    if request.method == 'POST':
        nome = request.form.get('nome')
        preco = request.form.get('preco')
        quantidade = request.form.get('quantidade_estoque')
        categoria_id = request.form.get('categoria_id')

        if nome and preco and quantidade and categoria_id:
            ProdutoModel.atualizar(id_produto, nome, preco, quantidade, categoria_id)
            flash("Produto atualizado com sucesso!", "sucesso")
            return redirect(url_for('produtos.index'))
        else:
            flash("Preencha todos os campos!", "erro")

    produto = ProdutoModel.buscar_por_id(id_produto)
    categorias = CategoriaModel.listar_todas()

    if not produto:
        flash("Produto não encontrado!", "erro")
        return redirect(url_for('produtos.index'))

    return render_template('produtos/editar.html', produto=produto, categorias=categorias)

@produto_bp.route('/deletar/<int:id_produto>')
def deletar(id_produto):
    ProdutoModel.deletar(id_produto)
    return redirect(url_for('produtos.index'))