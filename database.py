import mysql.connector

class gestao_estoqueDB:
    def __init__ (self, host="localhost", user="root", password="root", database="gestao_estoque_db"):
        self.conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
        self.cursor = self.conn.cursor(dictionary=True, buffered=True)

    def fechar(self):
        # Fecha a conexão
        self.cursor.close()
        self.conn.close()