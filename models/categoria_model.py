from database import gestao_estoqueDB #necessario importar a conexão com o banco antes de tudo.

class CategoriaModel:
    def listar_todas():
        db = gestao_estoqueDB()
        db.cursor.execute("SELECT * FROM categorias ORDER BY nome ASC")
        categorias = db.cursor.fetchall()
        db.fechar()
        return categorias

    def criar(nome):
        db = gestao_estoqueDB()
        sql = "INSERT INTO categorias (nome) VALUES (%s)"
        db.cursor.execute(sql, (nome,))
        db.conn.commit()
        db.fechar()

    def deletar(id_categoria):
        db = gestao_estoqueDB()
        sql = "DELETE FROM categorias WHERE id = %s"
        db.cursor.execute(sql, (id_categoria,))
        db.conn.commit()
        db.fechar()