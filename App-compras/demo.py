"""
Demonstração do Gerenciador de Lista de Compras.
Este arquivo mostra exemplos de uso dos TADs implementados.
"""

from tads import Produto, Categoria, LinkedList
import sys
import os

# IMPORTANTE: Configurar path ANTES de importar os TADs
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

# Importar os TADs (agora que o path está configurado)


def demonstrar_produto():
    """Demonstra o uso da classe Produto."""
    print("=" * 60)
    print("🛒 DEMONSTRAÇÃO - CLASSE PRODUTO")
    print("=" * 60)

    # Criando produtos
    print("📦 Criando produtos...")
    produtos = [
        Produto("Arroz", 5.50, Categoria.ALIMENTOS),
        Produto("Detergente", 3.20, Categoria.LIMPEZA),
        Produto("Camiseta", 25.90, Categoria.VESTUARIO),
        Produto("Leite", 4.80, Categoria.ALIMENTOS),
        Produto("Sabão em Pó", 8.50, Categoria.LIMPEZA)
    ]

    print(f"✅ {len(produtos)} produtos criados!")
    print()

    # Exibindo produtos
    print("📋 Lista de produtos:")
    for i, produto in enumerate(produtos, 1):
        print(f"{i:2d}. {produto}")

    print()
    return produtos


def demonstrar_linked_list():
    """Demonstra o uso da LinkedList."""
    print("=" * 60)
    print("🔗 DEMONSTRAÇÃO - LINKED LIST")
    print("=" * 60)

    # Criando lista
    lista = LinkedList[Produto]()
    print("📝 Lista vazia criada!")
    print(f"Tamanho: {len(lista)}")
    print(f"Está vazia: {lista.is_empty()}")
    print()

    # Adicionando produtos
    produtos = [
        Produto("Arroz", 5.50, Categoria.ALIMENTOS),
        Produto("Detergente", 3.20, Categoria.LIMPEZA),
        Produto("Camiseta", 25.90, Categoria.VESTUARIO),
        Produto("Leite", 4.80, Categoria.ALIMENTOS),
        Produto("Sabão em Pó", 8.50, Categoria.LIMPEZA)
    ]

    print("➕ Adicionando produtos...")
    for produto in produtos:
        lista.append(produto)
        print(f"  Adicionado: {produto.nome}")

    print(f"\n📊 Tamanho atual: {len(lista)}")
    print()

    # Exibindo lista
    print("📋 Conteúdo da lista:")
    for i, produto in enumerate(lista, 1):
        print(f"{i:2d}. {produto}")

    print()
    return lista


def demonstrar_operacoes_crud(lista: LinkedList[Produto]):
    """Demonstra operações CRUD."""
    print("=" * 60)
    print("🔧 DEMONSTRAÇÃO - OPERAÇÕES CRUD")
    print("=" * 60)

    # GET - Obter elemento
    print("📖 Obtendo elemento no índice 2:")
    produto = lista.get(2)
    print(f"  Produto: {produto}")
    print()

    # SET - Modificar elemento
    print("✏️ Modificando elemento no índice 1:")
    produto_antigo = lista.get(1)
    novo_produto = Produto("Detergente Premium", 4.50, Categoria.LIMPEZA)
    lista.set(1, novo_produto)
    print(f"  Antes: {produto_antigo}")
    print(f"  Depois: {novo_produto}")
    print()

    # INSERT_AT - Inserir elemento
    print("➕ Inserindo elemento no índice 2:")
    produto_novo = Produto("Macarrão", 3.90, Categoria.ALIMENTOS)
    lista.insert_at(2, produto_novo)
    print(f"  Inserido: {produto_novo}")
    print()

    # Exibir lista atualizada
    print("📋 Lista após modificações:")
    for i, produto in enumerate(lista, 1):
        print(f"{i:2d}. {produto}")

    print()

    # REMOVE_AT - Remover elemento
    print("🗑️ Removendo elemento no índice 3:")
    produto_removido = lista.remove_at(3)
    print(f"  Removido: {produto_removido}")
    print()

    # Exibir lista final
    print("📋 Lista final:")
    for i, produto in enumerate(lista, 1):
        print(f"{i:2d}. {produto}")

    print()


def demonstrar_algoritmos_ordenacao():
    """Demonstra os algoritmos de ordenação."""
    print("=" * 60)
    print("📊 DEMONSTRAÇÃO - ALGORITMOS DE ORDENAÇÃO")
    print("=" * 60)

    # Criar lista com produtos desordenados
    lista = LinkedList[Produto]()
    produtos_desordenados = [
        Produto("Zebra", 15.00, Categoria.VESTUARIO),
        Produto("Arroz", 5.50, Categoria.ALIMENTOS),
        Produto("Detergente", 3.20, Categoria.LIMPEZA),
        Produto("Banana", 2.80, Categoria.ALIMENTOS),
        Produto("Sabão", 8.50, Categoria.LIMPEZA),
        Produto("Camiseta", 25.90, Categoria.VESTUARIO)
    ]

    for produto in produtos_desordenados:
        lista.append(produto)

    print("📋 Lista original (desordenada):")
    for i, produto in enumerate(lista, 1):
        print(f"{i:2d}. {produto}")
    print()

    # Insertion Sort por nome
    print("🔤 Ordenando por NOME (Insertion Sort):")
    lista.insertion_sort(key=lambda p: p.nome.lower())
    for i, produto in enumerate(lista, 1):
        print(f"{i:2d}. {produto}")
    print()

    # Quick Sort por preço
    print("💰 Ordenando por PREÇO (Quick Sort):")
    lista.quick_sort(key=lambda p: p.preco)
    for i, produto in enumerate(lista, 1):
        print(f"{i:2d}. {produto}")
    print()

    # Merge Sort por categoria
    print("📂 Ordenando por CATEGORIA (Merge Sort):")
    lista.merge_sort(key=lambda p: p.categoria.value)
    for i, produto in enumerate(lista, 1):
        print(f"{i:2d}. {produto}")
    print()


def demonstrar_operacoes_auxiliares():
    """Demonstra operações auxiliares."""
    print("=" * 60)
    print("🛠️ DEMONSTRAÇÃO - OPERAÇÕES AUXILIARES")
    print("=" * 60)

    # Criar lista
    lista = LinkedList[Produto]()
    produtos = [
        Produto("Arroz", 5.50, Categoria.ALIMENTOS),
        Produto("Detergente", 3.20, Categoria.LIMPEZA),
        Produto("Camiseta", 25.90, Categoria.VESTUARIO),
        Produto("Leite", 4.80, Categoria.ALIMENTOS)
    ]

    for produto in produtos:
        lista.append(produto)

    print("📋 Lista original:")
    for i, produto in enumerate(lista, 1):
        print(f"{i:2d}. {produto}")
    print()

    # MOVE_UP
    print("⬆️ Movendo elemento do índice 2 para cima:")
    lista.move_up(2)
    for i, produto in enumerate(lista, 1):
        print(f"{i:2d}. {produto}")
    print()

    # MOVE_DOWN
    print("⬇️ Movendo elemento do índice 1 para baixo:")
    lista.move_down(1)
    for i, produto in enumerate(lista, 1):
        print(f"{i:2d}. {produto}")
    print()

    # TO_LIST
    print("📋 Convertendo para lista Python:")
    lista_python = lista.to_list()
    print(f"Tipo: {type(lista_python)}")
    print(f"Conteúdo: {lista_python}")
    print()

    # FROM_ITERABLE
    print("🔄 Recriando lista a partir de iterável:")
    lista_nova = LinkedList[Produto]()
    lista_nova.from_iterable(lista_python)
    print(f"Tamanho da nova lista: {len(lista_nova)}")
    for i, produto in enumerate(lista_nova, 1):
        print(f"{i:2d}. {produto}")
    print()

    # CLEAR
    print("🧹 Limpando lista:")
    lista_nova.clear()
    print(f"Tamanho após limpeza: {len(lista_nova)}")
    print(f"Está vazia: {lista_nova.is_empty()}")
    print()


def main():
    """Função principal da demonstração."""
    print("🛒 DEMONSTRAÇÃO DO GERENCIADOR DE LISTA DE COMPRAS")
    print("📚 Implementado com TADs: Produto e LinkedList")
    print("🔧 Algoritmos: Insertion Sort, Quick Sort, Merge Sort")
    print()

    try:
        # Demonstrações
        demonstrar_produto()
        lista = demonstrar_linked_list()
        demonstrar_operacoes_crud(lista)
        demonstrar_algoritmos_ordenacao()
        demonstrar_operacoes_auxiliares()

        print("=" * 60)
        print("✅ DEMONSTRAÇÃO CONCLUÍDA COM SUCESSO!")
        print("=" * 60)
        print("🌐 Para usar a interface web: streamlit run app/streamlit_app.py")
        print("💻 Para usar a interface terminal: python app/main.py")
        print("🚀 Para usar o script de inicialização: python run.py")

    except Exception as e:
        print(f"❌ Erro durante a demonstração: {e}")


if __name__ == "__main__":
    main()
