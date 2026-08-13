from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.categoria_model import CategoriaModel

categoria_bp = Blueprint('categorias', __name__, url_prefix='/categorias')

@categoria_bp.route('/')
def index():
    # chama o MODEL para buscar no banco de dados e enviar a camada de visualização.
    categorias = CategoriaModel.listar_todas()
    return render_template('categorias/index.html', categorias=categorias)

@categoria_bp.route('/criar', methods=['POST'])
def criar():
    nome = request.form.get('nome')
    CategoriaModel.criar(nome)
    flash("categoria cadastrada com sucesso!", "sucesso")
    return redirect(url_for('categorias.index'))

@categoria_bp.route('/deletar/<int:id_categoria>')
def deletar(id_categoria):
    categoria_bp.delete(id_categoria)
    return redirect(url_for('categorias.index'))