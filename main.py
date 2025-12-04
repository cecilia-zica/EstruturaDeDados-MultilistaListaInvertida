from produto import Produto
from banco_dados import BancoDeDados
from diretorio import Diretorio

# --- CONFIGURAÇÃO DAS FAIXAS DE PREÇO ---
FAIXA_A = "Barato (Até R$ 10.00)"
FAIXA_B = "Médio (R$ 10.01 a R$ 50.00)"
FAIXA_C = "Caro (Acima de R$ 50.00)"

TODAS_FAIXAS = [FAIXA_A, FAIXA_B, FAIXA_C]

def calcular_faixa_preco(preco):
    if preco <= 10.00: return FAIXA_A
    elif preco <= 50.00: return FAIXA_B
    else: return FAIXA_C

def main():
    db = BancoDeDados()
    indice_categoria = Diretorio()
    indice_marca = Diretorio()
    # No índice, passamos as faixas para garantir que existam
    indice_preco = Diretorio(chaves_pre_definidas=TODAS_FAIXAS)



    #  FUNÇÃO PARA CRIAR MENUS DINÂMICOS
    def selecionar_opcao_disponivel(diretorio, nome_campo, ordem_especifica=None):
        chaves = diretorio.listar_chaves()
        if not chaves:
            print(f"Não há {nome_campo} cadastrados ainda.")
            return None
        
        if ordem_especifica:
            # Só adiciona se a chave realmente existir no diretório atual
            chaves = [k for k in ordem_especifica if k in chaves]
        else:
            chaves.sort()
        
        print(f"\n--- Selecione {nome_campo}: ---")
        for i, chave in enumerate(chaves):
            print(f"{i+1}. {chave}")
            
        while True:
            try:
                escolha = int(input("Digite o número da opção: "))
                if 1 <= escolha <= len(chaves):
                    return chaves[escolha - 1]
                print("Número inválido.")
            except ValueError:
                print("Digite apenas números.")

    def adicionar_produto_sistema(nome, categoria, marca, preco):
        categoria = categoria.title()
        marca = marca.title()
        p = Produto(0, nome, categoria, marca, preco)
        
        if db.cadastrar_produto(p):
            indice_categoria.adicionar(categoria, p.id)
            indice_marca.adicionar(marca, p.id)
            faixa = calcular_faixa_preco(p.preco)
            indice_preco.adicionar(faixa, p.id)
            return True
        return False




    # --- CARGA DE DADOS AUTOMÁTICA ---
    print(">>> Realizando Carga Inicial de Dados...")
    adicionar_produto_sistema("Arroz Tio João 5kg", "Alimentos", "Tio João", 25.90)
    adicionar_produto_sistema("Feijão Preto 1kg", "Alimentos", "Kicaldo", 8.50)
    adicionar_produto_sistema("Macarrão Espaguete", "Alimentos", "Renata", 3.99)
    adicionar_produto_sistema("Molho de Tomate", "Alimentos", "Elefante", 2.50)
    adicionar_produto_sistema("Azeite de Oliva", "Alimentos", "Gallo", 45.00)
    adicionar_produto_sistema("Chocolate Barra", "Alimentos", "Nestlé", 6.50)
    adicionar_produto_sistema("Biscoito Recheado", "Alimentos", "Nestlé", 3.50)
    adicionar_produto_sistema("Coca Cola 2L", "Bebidas", "Coca-Cola", 9.00)
    adicionar_produto_sistema("Cerveja Heineken", "Bebidas", "Heineken", 6.00)
    adicionar_produto_sistema("Whisky Red Label", "Bebidas", "Johnnie Walker", 120.00)
    adicionar_produto_sistema("Vinho Tinto Suave", "Bebidas", "Pérgola", 22.00)
    adicionar_produto_sistema("Suco de Uva 1.5L", "Bebidas", "Del Valle", 12.00)
    adicionar_produto_sistema("Sabão Omo Lavagem", "Limpeza", "Omo", 35.00)
    adicionar_produto_sistema("Detergente Líquido", "Limpeza", "Ypê", 2.50)
    adicionar_produto_sistema("Papel Higiênico 12un", "Higiene", "Neve", 32.00)
    adicionar_produto_sistema("Shampoo Ceranidas", "Higiene", "Seda", 12.00)
    adicionar_produto_sistema("Picanha a Vácuo kg", "Carnes", "Friboi", 89.90)
    adicionar_produto_sistema("Filé de Frango kg", "Carnes", "Sadia", 22.00)
    adicionar_produto_sistema("Leite Integral 1L", "Laticínios", "Tirol", 4.59)
    adicionar_produto_sistema("Queijo Mussarela kg", "Laticínios", "Sadia", 48.90)




# LOOP PRINCIPAL (MENU)
    while True:
        print("\n" + "="*40)
        print("   SUPERMERCADO - SISTEMA DE BUSCA")
        print("="*40)
        print("1. Cadastrar Novo Produto")
        print("2. Listar Todos")
        print("3. Consulta Simples (1 Critério)")
        print("4. Consulta Composta (2 Critérios)")
        print("5. Remover Produto")
        print("0. Sair")
        
        opcao = input("Escolha: ")

        if opcao == "1":
            print("\n--- Novo Cadastro ---")
            nome = input("Nome: ")
            
            # Exibe chaves existentes para evitar duplicidade semântica
            print("(Categorias existentes: " + ", ".join(indice_categoria.listar_chaves()) + ")")
            cat = input("Categoria (Digite uma nova ou existente): ")
            marca = input("Marca: ")
            
            # Validação de consistência para dados contínuos (Preço)
            while True:
                try:
                    preco = float(input("Preço: "))
                    if preco > 0: break
                    print("Erro: O preço deve ser maior que zero!")
                except ValueError:
                    print("Erro: Digite um número válido.")

            # Insere no Banco e atualiza os 3 índices invertidos simultaneamente
            if adicionar_produto_sistema(nome, cat, marca, preco):
                print("Produto cadastrado com sucesso!")

        elif opcao == "2":
            # Itera sobre a estrutura principal de armazenamento
            produtos = db.listar_todos()
            if not produtos: print("Nenhum produto cadastrado.")
            for p in produtos: print(p)

        elif opcao == "3":
            print("\nBuscar por: 1-Categoria | 2-Marca | 3-Preço")
            tipo = input("> ")
            termo = None
            
            # Seleção via menu dinâmico para garantir acerto na chave de busca
            if tipo == "1": 
                termo = selecionar_opcao_disponivel(indice_categoria, "uma Categoria")
            elif tipo == "2": 
                termo = selecionar_opcao_disponivel(indice_marca, "uma Marca")
            elif tipo == "3":
                termo = selecionar_opcao_disponivel(indice_preco, "uma Faixa de Preço", ordem_especifica=TODAS_FAIXAS)
            
            if termo:
                print(f"\nBuscando por: {termo}")
                ids = []
                
                if tipo == "1": ids = indice_categoria.buscar(termo)
                elif tipo == "2": ids = indice_marca.buscar(termo)
                elif tipo == "3": ids = indice_preco.buscar(termo)
                
                print(f"Encontrados: {len(ids)}")
                # Busca o objeto completo no banco usando o ID
                for i in ids: print(db.buscar_por_id(i))

        elif opcao == "4":
            print("\n--- Consulta Composta (Interseção) ---")
            
            # Função auxiliar para capturar os critérios de filtragem
            def obter_set_busca_com_menu(texto_titulo):
                print(f"\n>> {texto_titulo}")
                print("Escolha o tipo de filtro: 1-Categoria | 2-Marca | 3-Preço")
                escolha = input("> ")
                
                termo = None
                lista_ids = []
                
                if escolha == "1": 
                    termo = selecionar_opcao_disponivel(indice_categoria, "Categoria")
                    if termo: lista_ids = indice_categoria.buscar(termo)
                elif escolha == "2": 
                    termo = selecionar_opcao_disponivel(indice_marca, "Marca")
                    if termo: lista_ids = indice_marca.buscar(termo)
                elif escolha == "3": 
                    termo = selecionar_opcao_disponivel(indice_preco, "Faixa de Preço", ordem_especifica=TODAS_FAIXAS)
                    if termo: lista_ids = indice_preco.buscar(termo)
                
                if termo:
                    print(f"Selecionado: {termo}")
                    return set(lista_ids) # Retorna como Cconjunto
                return set()

            # dois conjuntos de IDs para comparação
            set_a = obter_set_busca_com_menu("PRIMEIRO FILTRO")
            if not set_a:
                print("Cancelado ou nenhum produto encontrado.")
            else:
                set_b = obter_set_busca_com_menu("SEGUNDO FILTRO")
                
                # LÓGICA: Interseção de conjuntos (Operação AND)
                resultado = set_a.intersection(set_b)
                
                print(f"\n=== RESULTADO FINAL ({len(resultado)} produtos) ===")
                for i in resultado:
                    print(db.buscar_por_id(i))

        elif opcao == "5":
            try:
                id_rem = int(input("ID para remover: "))
                # Remove do banco principal
                if db.remover_por_id(id_rem):
                    # Garante integridade referencial removendo o ID de todos os índices
                    indice_categoria.remover_do_indice(id_rem)
                    indice_marca.remover_do_indice(id_rem)
                    indice_preco.remover_do_indice(id_rem)
                    print("Produto removido.")
                else:
                    print("ID não encontrado.")
            except:
                print("Erro no ID.")

        elif opcao == "0":
            break

if __name__ == "__main__":
    main()