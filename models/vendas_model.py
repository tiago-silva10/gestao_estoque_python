from database import gestao_estoqueDB

class VendaModel:
    def listar_todas():
        db = gestao_estoqueDB()
        sql = """
            SELECT v.id, v.data_venda, v.valor_total, 
                    p.nome AS produto_nome, iv.quantidade, iv.preco_unitario
            FROM vendas v
            JOIN itens_venda iv ON v.id = iv.venda_id
            JOIN produtos p ON iv.produto_id = p.id
            ORDER BY v.data_venda DESC
            """
        db.cursor.execute(sql)
        vendas = db.cursor.fetchall()
        db.fechar()
        return vendas

    def registrar_venda(produto_id, quantidade):
        db = gestao_estoqueDB()
        try:
            produto_id = int(produto_id)
            quantidade = int(quantidade)

            # Busca o produto para conferir estoque e preço
            db.cursor.execute("SELECT preco, quantidade_estoque FROM produtos WHERE id = %s", (produto_id,))
            produto = db.cursor.fetchone()

            if not produto:
                db.fechar()
                return False, "Produto não encontrado!"

            if produto['quantidade_estoque'] < quantidade:
                db.fechar()
                return False, f"Estoque insuficiente! Disponível: {produto['quantidade_estoque']} un."

            valor_unitario = produto['preco']
            valor_total = valor_unitario * quantidade

            # Insere o registro na tabela de Vendas
            sql_venda = "INSERT INTO vendas (valor_total) VALUES (%s)"
            db.cursor.execute(sql_venda, (valor_total,))
            venda_id = db.cursor.lastrowid

            # Insere o item na tabela de Itens da Venda
            sql_item = """
                INSERT INTO itens_venda (venda_id, produto_id, quantidade, preco_unitario)
                VALUES (%s, %s, %s, %s)
            """

            db.cursor.execute(sql_item, (venda_id, produto_id, quantidade, valor_unitario))

            # Atualiza no estoque do produto
            sql_estoque = "UPDATE produtos SET quantidade_estoque = quantidade_estoque - %s WHERE id = %s"
            db.cursor.execute(sql_estoque, (quantidade, produto_id))

            # confirma todas as alterações no banco
            db.conn.commit()
            db.fechar()
            return True, "Venda realizada com sucesso!"

        except Exception as e:
            db.conn.rollback()  # Se der erro, desfaz tudo
            db.fechar()
            return False, f"Erro ao processar venda: {str(e)}"