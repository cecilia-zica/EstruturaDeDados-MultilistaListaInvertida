from produto import Produto

class BancoDeDados:
    def __init__(self):
        self.dados = {} 
        self.ultimo_id = 0 

    def cadastrar_produto(self, produto):
        """
        Recebe o produto, GERA UM NOVO ID para ele e salva.
        """
        self.ultimo_id += 1        # Incrementa o contador
        produto.id = self.ultimo_id # Define o ID no objeto produto
        
        self.dados[produto.id] = produto
        return True

    def buscar_por_id(self, id):
        return self.dados.get(id)

    def remover_por_id(self, id):
        if id in self.dados:
            del self.dados[id]
            return True
        return False

    def listar_todos(self):
        return list(self.dados.values())