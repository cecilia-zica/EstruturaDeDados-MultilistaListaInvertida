class Diretorio:
    def __init__(self, chaves_pre_definidas=None):
        """
        Inicializa o índice invertido (Dicionário).
        Se 'chaves_pre_definidas' for fornecido (ex: faixas de preço),
        as listas são pré-alocadas imediatamente.
        """
        self.indice = {}

        if chaves_pre_definidas:
            for chave in chaves_pre_definidas:
                self.indice[chave] = []

    def adicionar(self, chave, id_produto):
        """
        Adiciona o ID do produto à lista correspondente à chave.
        Cria a chave dinamicamente se ela não existir (para dados discretos).
        Evita duplicidade de IDs na mesma lista.
        """
        if chave not in self.indice:
            self.indice[chave] = []
        
        if id_produto not in self.indice[chave]:
            self.indice[chave].append(id_produto)

    def buscar(self, chave):
        """
        Retorna a lista de IDs associados à chave solicitada.
        Retorna lista vazia caso a chave não exista.
        """
        return self.indice.get(chave, [])

    def remover_do_indice(self, id_produto):
        """
        Percorre todas as chaves do índice e remove o ID do produto
        """
        for chave in self.indice:
            lista_ids = self.indice[chave]
            if id_produto in lista_ids:
                lista_ids.remove(id_produto)

    def listar_chaves(self):
        """
        Retorna uma lista contendo todas as chaves (categorias ou faixas)
        atualmente cadastradas no índice.
        """
        return list(self.indice.keys())