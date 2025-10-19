"""
Aplicação principal do Gerenciador de Lista de Compras.
Interface de linha de comando para gerenciar produtos usando TADs.
"""

import sys
import os
from typing import List, Optional

# Adiciona o diretório pai ao path para importar os TADs
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tads import Produto, Categoria, LinkedList


class GerenciadorCompras:
    """Classe principal para gerenciar a lista de compras."""
    
    def __init__(self):
        self.lista_produtos = LinkedList[Produto]()
        self.categorias_disponiveis = [cat.value for cat in Categoria]
    
    def adicionar_produto(self) -> None:
        """Adiciona um novo produto à lista."""
        print("\n=== ADICIONAR PRODUTO ===")
        
        try:
            nome = input("Nome do produto: ").strip()
            if not nome:
                print("❌ Nome não pode estar vazio!")
                return
            
            preco_str = input("Preço (R$): ").strip()
            try:
                preco = float(preco_str.replace(',', '.'))
            except ValueError:
                print("❌ Preço inválido!")
                return
            
            print(f"\nCategorias disponíveis: {', '.join(self.categorias_disponiveis)}")
            categoria_str = input("Categoria: ").strip().lower()
            
            try:
                produto = Produto(nome, preco, categoria_str)
                self.lista_produtos.append(produto)
                print(f"✅ Produto '{nome}' adicionado com sucesso!")
            except ValueError as e:
                print(f"❌ Erro: {e}")
                
        except KeyboardInterrupt:
            print("\n❌ Operação cancelada!")
    
    def listar_produtos(self) -> None:
        """Lista todos os produtos da lista."""
        print("\n=== LISTA DE PRODUTOS ===")
        
        if self.lista_produtos.is_empty():
            print("📝 Lista vazia!")
            return
        
        total = 0.0
        for i, produto in enumerate(self.lista_produtos, 1):
            print(f"{i:2d}. {produto}")
            total += produto.preco
        
        print(f"\n💰 Total: R$ {total:.2f}")
        print(f"📊 Total de itens: {len(self.lista_produtos)}")
    
    def remover_produto(self) -> None:
        """Remove um produto da lista."""
        if self.lista_produtos.is_empty():
            print("❌ Lista vazia!")
            return
        
        print("\n=== REMOVER PRODUTO ===")
        self.listar_produtos()
        
        try:
            indice_str = input("\nDigite o número do produto a remover: ").strip()
            indice = int(indice_str) - 1
            
            if 0 <= indice < len(self.lista_produtos):
                produto_removido = self.lista_produtos.remove_at(indice)
                print(f"✅ Produto '{produto_removido.nome}' removido!")
            else:
                print("❌ Índice inválido!")
                
        except (ValueError, IndexError):
            print("❌ Entrada inválida!")
        except KeyboardInterrupt:
            print("\n❌ Operação cancelada!")
    
    def editar_produto(self) -> None:
        """Edita um produto existente."""
        if self.lista_produtos.is_empty():
            print("❌ Lista vazia!")
            return
        
        print("\n=== EDITAR PRODUTO ===")
        self.listar_produtos()
        
        try:
            indice_str = input("\nDigite o número do produto a editar: ").strip()
            indice = int(indice_str) - 1
            
            if not (0 <= indice < len(self.lista_produtos)):
                print("❌ Índice inválido!")
                return
            
            produto_atual = self.lista_produtos.get(indice)
            print(f"\nEditando: {produto_atual}")
            
            # Novo nome
            novo_nome = input(f"Nome atual: '{produto_atual.nome}' | Novo nome (Enter para manter): ").strip()
            if not novo_nome:
                novo_nome = produto_atual.nome
            
            # Novo preço
            novo_preco_str = input(f"Preço atual: R$ {produto_atual.preco:.2f} | Novo preço (Enter para manter): ").strip()
            if not novo_preco_str:
                novo_preco = produto_atual.preco
            else:
                try:
                    novo_preco = float(novo_preco_str.replace(',', '.'))
                except ValueError:
                    print("❌ Preço inválido!")
                    return
            
            # Nova categoria
            print(f"Categoria atual: '{produto_atual.categoria.value}'")
            print(f"Categorias disponíveis: {', '.join(self.categorias_disponiveis)}")
            nova_categoria_str = input("Nova categoria (Enter para manter): ").strip()
            if not nova_categoria_str:
                nova_categoria = produto_atual.categoria.value
            else:
                nova_categoria = nova_categoria_str.lower()
            
            try:
                novo_produto = Produto(novo_nome, novo_preco, nova_categoria)
                self.lista_produtos.set(indice, novo_produto)
                print(f"✅ Produto editado com sucesso!")
            except ValueError as e:
                print(f"❌ Erro: {e}")
                
        except (ValueError, IndexError):
            print("❌ Entrada inválida!")
        except KeyboardInterrupt:
            print("\n❌ Operação cancelada!")
    
    def mover_produto(self) -> None:
        """Move um produto para cima ou para baixo na lista."""
        if self.lista_produtos.is_empty():
            print("❌ Lista vazia!")
            return
        
        print("\n=== MOVER PRODUTO ===")
        self.listar_produtos()
        
        try:
            indice_str = input("\nDigite o número do produto a mover: ").strip()
            indice = int(indice_str) - 1
            
            if not (0 <= indice < len(self.lista_produtos)):
                print("❌ Índice inválido!")
                return
            
            print("\n1. Mover para cima")
            print("2. Mover para baixo")
            opcao = input("Escolha uma opção: ").strip()
            
            if opcao == "1":
                if indice > 0:
                    self.lista_produtos.move_up(indice)
                    print("✅ Produto movido para cima!")
                else:
                    print("❌ Produto já está no topo!")
            elif opcao == "2":
                if indice < len(self.lista_produtos) - 1:
                    self.lista_produtos.move_down(indice)
                    print("✅ Produto movido para baixo!")
                else:
                    print("❌ Produto já está no final!")
            else:
                print("❌ Opção inválida!")
                
        except (ValueError, IndexError):
            print("❌ Entrada inválida!")
        except KeyboardInterrupt:
            print("\n❌ Operação cancelada!")
    
    def ordenar_produtos(self) -> None:
        """Ordena os produtos usando diferentes algoritmos."""
        if self.lista_produtos.is_empty():
            print("❌ Lista vazia!")
            return
        
        print("\n=== ORDENAR PRODUTOS ===")
        print("1. Ordenar por nome (Insertion Sort)")
        print("2. Ordenar por preço (Quick Sort)")
        print("3. Ordenar por categoria (Merge Sort)")
        
        try:
            opcao = input("Escolha uma opção: ").strip()
            
            if opcao == "1":
                self.lista_produtos.insertion_sort(key=lambda p: p.nome.lower())
                print("✅ Produtos ordenados por nome!")
            elif opcao == "2":
                self.lista_produtos.quick_sort(key=lambda p: p.preco)
                print("✅ Produtos ordenados por preço!")
            elif opcao == "3":
                self.lista_produtos.merge_sort(key=lambda p: p.categoria.value)
                print("✅ Produtos ordenados por categoria!")
            else:
                print("❌ Opção inválida!")
                
        except KeyboardInterrupt:
            print("\n❌ Operação cancelada!")
    
    def buscar_produtos(self) -> None:
        """Busca produtos por nome ou categoria."""
        if self.lista_produtos.is_empty():
            print("❌ Lista vazia!")
            return
        
        print("\n=== BUSCAR PRODUTOS ===")
        print("1. Buscar por nome")
        print("2. Buscar por categoria")
        
        try:
            opcao = input("Escolha uma opção: ").strip()
            termo = input("Digite o termo de busca: ").strip().lower()
            
            if not termo:
                print("❌ Termo de busca não pode estar vazio!")
                return
            
            encontrados = []
            
            if opcao == "1":
                for i, produto in enumerate(self.lista_produtos):
                    if termo in produto.nome.lower():
                        encontrados.append((i, produto))
            elif opcao == "2":
                for i, produto in enumerate(self.lista_produtos):
                    if termo in produto.categoria.value.lower():
                        encontrados.append((i, produto))
            else:
                print("❌ Opção inválida!")
                return
            
            if encontrados:
                print(f"\n🔍 Encontrados {len(encontrados)} produto(s):")
                for i, produto in encontrados:
                    print(f"{i+1:2d}. {produto}")
            else:
                print("❌ Nenhum produto encontrado!")
                
        except KeyboardInterrupt:
            print("\n❌ Operação cancelada!")
    
    def estatisticas(self) -> None:
        """Mostra estatísticas da lista de compras."""
        print("\n=== ESTATÍSTICAS ===")
        
        if self.lista_produtos.is_empty():
            print("📝 Lista vazia!")
            return
        
        total_preco = sum(produto.preco for produto in self.lista_produtos)
        total_itens = len(self.lista_produtos)
        
        # Estatísticas por categoria
        categorias_count = {}
        categorias_preco = {}
        
        for produto in self.lista_produtos:
            cat = produto.categoria.value
            categorias_count[cat] = categorias_count.get(cat, 0) + 1
            categorias_preco[cat] = categorias_preco.get(cat, 0) + produto.preco
        
        print(f"📊 Total de itens: {total_itens}")
        print(f"💰 Valor total: R$ {total_preco:.2f}")
        print(f"💵 Valor médio por item: R$ {total_preco/total_itens:.2f}")
        
        print("\n📋 Por categoria:")
        for categoria in self.categorias_disponiveis:
            count = categorias_count.get(categoria, 0)
            preco = categorias_preco.get(categoria, 0)
            if count > 0:
                print(f"  {categoria.capitalize()}: {count} item(s) - R$ {preco:.2f}")
    
    def limpar_lista(self) -> None:
        """Remove todos os produtos da lista."""
        if self.lista_produtos.is_empty():
            print("❌ Lista já está vazia!")
            return
        
        print("\n⚠️  ATENÇÃO: Esta ação irá remover TODOS os produtos!")
        confirmacao = input("Digite 'CONFIRMAR' para prosseguir: ").strip()
        
        if confirmacao == "CONFIRMAR":
            self.lista_produtos.clear()
            print("✅ Lista limpa com sucesso!")
        else:
            print("❌ Operação cancelada!")
    
    def menu_principal(self) -> None:
        """Exibe o menu principal da aplicação."""
        while True:
            print("\n" + "="*50)
            print("🛒 GERENCIADOR DE LISTA DE COMPRAS")
            print("="*50)
            print("1. 📝 Listar produtos")
            print("2. ➕ Adicionar produto")
            print("3. ✏️  Editar produto")
            print("4. 🗑️  Remover produto")
            print("5. 🔄 Mover produto")
            print("6. 📊 Ordenar produtos")
            print("7. 🔍 Buscar produtos")
            print("8. 📈 Estatísticas")
            print("9. 🧹 Limpar lista")
            print("0. 🚪 Sair")
            print("="*50)
            
            try:
                opcao = input("Escolha uma opção: ").strip()
                
                if opcao == "0":
                    print("\n👋 Obrigado por usar o Gerenciador de Compras!")
                    break
                elif opcao == "1":
                    self.listar_produtos()
                elif opcao == "2":
                    self.adicionar_produto()
                elif opcao == "3":
                    self.editar_produto()
                elif opcao == "4":
                    self.remover_produto()
                elif opcao == "5":
                    self.mover_produto()
                elif opcao == "6":
                    self.ordenar_produtos()
                elif opcao == "7":
                    self.buscar_produtos()
                elif opcao == "8":
                    self.estatisticas()
                elif opcao == "9":
                    self.limpar_lista()
                else:
                    print("❌ Opção inválida!")
                    
            except KeyboardInterrupt:
                print("\n\n👋 Obrigado por usar o Gerenciador de Compras!")
                break
            except Exception as e:
                print(f"❌ Erro inesperado: {e}")


def main():
    """Função principal da aplicação."""
    print("🛒 Bem-vindo ao Gerenciador de Lista de Compras!")
    print("📚 Implementado com TADs: Produto e LinkedList")
    print("🔧 Algoritmos de ordenação: Insertion Sort, Quick Sort, Merge Sort")
    
    gerenciador = GerenciadorCompras()
    gerenciador.menu_principal()


if __name__ == "__main__":
    main()


