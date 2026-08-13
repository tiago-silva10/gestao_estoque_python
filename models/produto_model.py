from database import gestao_estoqueDB

class ProdutoModel:
    @staticmethod
    def listar_todos():
        db = gestao_estoqueDB()
        sql = """
            SELECT 
                p.id, 
                p.nome, 
                p.preco, 
                p.quantidade_estoque, 
                c.nome AS categoria_nome 
            FROM produtos p
            LEFT JOIN categorias c ON p.categoria_id = c.id
            ORDER BY p.nome ASC
        """
        db.cursor.execute(sql)
        produtos = db.cursor.fetchall()
        db.fechar()
        return produtos

    @staticmethod
    def buscar_por_id(id_produto):
         db = gestao_estoqueDB()
         sql = "SELECT * FROM produtos WHERE id = %s"
         db.cursor.execute(sql, (id_produto,))
         produto = db.cursor.fetchone()
         db.fechar()
         return produto

    @staticmethod
    def criar(nome, preco, quantidade_estoque, categoria_id):
        db = gestao_estoqueDB()
        sql = "INSERT INTO produtos (nome, preco, quantidade_estoque, categoria_id) VALUES (%s, %s, %s, %s)"
        db.cursor.execute(sql, (nome, preco, quantidade_estoque, categoria_id))
        db.conn.commit()
        db.fechar()

    @staticmethod
    def atualizar(id_produto, nome, preco, quantidade_estoque, categoria_id):
        db = gestao_estoqueDB()
        sql = """
            UPDATE produtos
            SET nome = %s, preco = %s, quantidade_estoque = %s, categoria_id = %s
            WHERE id = %s
            """
        db.cursor.execute(sql, (nome, preco, quantidade_estoque, categoria_id, id_produto))
        db.conn.commit()
        db.fechar()

    @staticmethod
    def deletar(id_produto):
            db = gestao_estoqueDB()
            sql = "DELETE FROM produtos WHERE id = %s"
            db.cursor.execute(sql, (id_produto,))
            db.conn.commit()
            db.fechar()