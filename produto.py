class Produto:
    def __init__(self, id, nome, categoria, marca, preco):
        self.id = id
        self.nome = nome
        self.categoria = categoria
        self.marca = marca
        self.preco = preco

    def __str__(self):
        return f"[ID: {self.id}] {self.nome} | {self.categoria} | {self.marca} | R$ {self.preco:.2f}"