import os
import sys

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)
    
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from typing import List, Optional

from plotly.subplots import make_subplots
from tads import Produto, Categoria, LinkedList

# IMPORTANTE: Configurar path ANTES de importar os TADs


#


# IMPORTANTE: Configurar path ANTES de importar os TADs

# Importar os TADs (agora que o path está configurado)

# Configuração da página
st.set_page_config(
    page_title="🛒 Lista de Compras",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .success-message {
        background-color: #d4edda;
        color: #155724;
        padding: 0.75rem;
        border-radius: 0.375rem;
        border: 1px solid #c3e6cb;
    }
    .error-message {
        background-color: #f8d7da;
        color: #721c24;
        padding: 0.75rem;
        border-radius: 0.375rem;
        border: 1px solid #f5c6cb;
    }
    .warning-message {
        background-color: #fff3cd;
        color: #856404;
        padding: 0.75rem;
        border-radius: 0.375rem;
        border: 1px solid #ffeaa7;
    }
</style>
""", unsafe_allow_html=True)


def initialize_session_state():
    """Inicializa o estado da sessão."""
    if 'lista_produtos' not in st.session_state:
        st.session_state.lista_produtos = LinkedList[Produto]()

    if 'produto_editando' not in st.session_state:
        st.session_state.produto_editando = None

    if 'indice_editando' not in st.session_state:
        st.session_state.indice_editando = None
    
    if 'mensagem_confirmacao' not in st.session_state:
        st.session_state.mensagem_confirmacao = None


def get_categoria_icon(categoria: Categoria) -> str:
    """Retorna ícone para cada categoria."""
    icons = {
        Categoria.LIMPEZA: "🧽",
        Categoria.ALIMENTOS: "🍎",
        Categoria.VESTUARIO: "👕"
    }
    return icons.get(categoria, "📦")


def display_produto_card(produto: Produto, index: int, key_prefix: str = ""):
    """Exibe um produto em formato de card."""
    col1, col2, col3, col4 = st.columns([3, 2, 1, 1])

    with col1:
        st.write(f"**{get_categoria_icon(produto.categoria)} {produto.categoria.value.capitalize()} - {produto.nome}**")

    with col2:
        st.write(f"R$ {produto.preco:.2f}")

    with col3:
        if st.button("✏️", key=f"{key_prefix}edit_{index}", help="Editar produto"):
            st.session_state.produto_editando = produto
            st.session_state.indice_editando = index
            st.rerun()

    with col4:
        if st.button("🗑️", key=f"{key_prefix}delete_{index}", help="Remover produto"):
            try:
                nome_produto = produto.nome
                st.session_state.lista_produtos.remove_at(index)
                st.session_state.mensagem_confirmacao = {
                    'tipo': 'aviso',
                    'mensagem': f"🗑️ Produto '{nome_produto}' removido da lista de compras!"
                }
                st.toast(f"🗑️ Produto removido!", icon="🗑️")
                st.rerun()
            except IndexError:
                st.error("Erro ao remover produto!")


def adicionar_produto():
    """Interface para adicionar produto."""
    st.subheader("➕ Adicionar Novo Produto")

    with st.form("adicionar_produto_form"):
        col1, col2 = st.columns(2)

        with col1:
            nome = st.text_input("Nome do produto", placeholder="Ex: Arroz")
            preco = st.number_input(
                "Preço (R$)", min_value=0.0, step=0.01, format="%.2f")

        with col2:
            categoria = st.selectbox(
                "Categoria",
                options=[cat.value for cat in Categoria],
                format_func=lambda x: f"{get_categoria_icon(Categoria(x))} {x.capitalize()}"
            )

        submitted = st.form_submit_button("Adicionar Produto", type="primary")

        if submitted:
            if nome.strip():
                try:
                    produto = Produto(nome.strip(), preco, categoria)
                    st.session_state.lista_produtos.append(produto)
                    st.session_state.mensagem_confirmacao = {
                        'tipo': 'sucesso',
                        'mensagem': f"✅ Produto '{nome}' adicionado com sucesso! (R$ {preco:.2f} - {get_categoria_icon(Categoria(categoria))} {categoria.capitalize()})"
                    }
                    st.toast(f"✅ Produto '{nome}' adicionado!", icon="✅")
                    st.rerun()
                except ValueError as e:
                    st.error(f"❌ Erro: {e}")
            else:
                st.error("❌ Nome do produto não pode estar vazio!")


def editar_produto():
    """Interface para editar produto."""
    if st.session_state.produto_editando is None:
        return

    st.subheader("✏️ Editar Produto")
    produto = st.session_state.produto_editando

    with st.form("editar_produto_form"):
        col1, col2 = st.columns(2)

        with col1:
            novo_nome = st.text_input("Nome", value=produto.nome)
            novo_preco = st.number_input(
                "Preço (R$)", value=produto.preco, min_value=0.0, step=0.01, format="%.2f")

        with col2:
            nova_categoria = st.selectbox(
                "Categoria",
                options=[cat.value for cat in Categoria],
                index=list(Categoria).index(produto.categoria),
                format_func=lambda x: f"{get_categoria_icon(Categoria(x))} {x.capitalize()}"
            )

        col1, col2 = st.columns(2)
        with col1:
            salvar = st.form_submit_button("💾 Salvar", type="primary")
        with col2:
            cancelar = st.form_submit_button("❌ Cancelar")

        if salvar:
            if novo_nome.strip():
                try:
                    novo_produto = Produto(
                        novo_nome.strip(), novo_preco, nova_categoria)
                    st.session_state.lista_produtos.set(
                        st.session_state.indice_editando, novo_produto)
                    st.session_state.mensagem_confirmacao = {
                        'tipo': 'sucesso',
                        'mensagem': f"✏️ Produto editado com sucesso! '{novo_nome}' (R$ {novo_preco:.2f} - {get_categoria_icon(Categoria(nova_categoria))} {nova_categoria.capitalize()})"
                    }
                    st.session_state.produto_editando = None
                    st.session_state.indice_editando = None
                    st.toast(f"✏️ Produto '{novo_nome}' editado!", icon="✏️")
                    st.rerun()
                except ValueError as e:
                    st.error(f"❌ Erro: {e}")
            else:
                st.error("❌ Nome do produto não pode estar vazio!")

        if cancelar:
            st.session_state.produto_editando = None
            st.session_state.indice_editando = None
            st.rerun()


def listar_produtos():
    """Interface para listar produtos."""
    st.subheader("📝 Lista de Compras")

    if st.session_state.lista_produtos.is_empty():
        st.info("📝 Lista de compras vazia! Adicione alguns produtos para começar.")
        return

    # Estatísticas rápidas
    total_preco = sum(
        produto.preco for produto in st.session_state.lista_produtos)
    total_itens = len(st.session_state.lista_produtos)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total de Itens", total_itens)
    with col2:
        st.metric("Valor Total", f"R$ {total_preco:.2f}")
    with col3:
        st.metric("Valor Médio", f"R$ {total_preco/total_itens:.2f}")

    st.divider()

    # Botões de ordenação
    st.markdown("**📊 Ordenar Lista de Compras:**")
    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("🔤 Ordenar por Nome", help="Insertion Sort", use_container_width=True):
            st.session_state.lista_produtos.insertion_sort(
                key=lambda p: p.nome.lower())
            st.success("✅ Produtos ordenados por nome!")
            st.rerun()

    with col2:
        if st.button("💰 Ordenar por Preço", help="Quick Sort", use_container_width=True):
            st.session_state.lista_produtos.quick_sort(key=lambda p: p.preco)
            st.success("✅ Produtos ordenados por preço!")
            st.rerun()

    with col3:
        if st.button("📂 Ordenar por Categoria", help="Merge Sort", use_container_width=True):
            st.session_state.lista_produtos.merge_sort(
                key=lambda p: p.categoria.value)
            st.success("✅ Produtos ordenados por categoria!")
            st.rerun()

    st.divider()

    # Lista de produtos
    for i, produto in enumerate(st.session_state.lista_produtos):
        display_produto_card(produto, i)


def ordenar_produtos():
    """Interface para ordenar produtos."""
    st.subheader("📊 Ordenar Produtos")

    if st.session_state.lista_produtos.is_empty():
        st.info("📝 Lista vazia! Adicione alguns produtos para ordenar.")
        return

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("🔤 Ordenar por Nome", help="Insertion Sort"):
            st.session_state.lista_produtos.insertion_sort(
                key=lambda p: p.nome.lower())
            st.success("✅ Produtos ordenados por nome!")
            st.rerun()

    with col2:
        if st.button("💰 Ordenar por Preço", help="Quick Sort"):
            st.session_state.lista_produtos.quick_sort(key=lambda p: p.preco)
            st.success("✅ Produtos ordenados por preço!")
            st.rerun()

    with col3:
        if st.button("📂 Ordenar por Categoria", help="Merge Sort"):
            st.session_state.lista_produtos.merge_sort(
                key=lambda p: p.categoria.value)
            st.success("✅ Produtos ordenados por categoria!")
            st.rerun()


def buscar_produtos():
    """Interface para buscar produtos."""
    st.subheader("🔍 Buscar Produtos")

    if st.session_state.lista_produtos.is_empty():
        st.info("📝 Lista de compras vazia! Adicione alguns produtos para buscar.")
        return

    col1, col2 = st.columns([3, 1])

    with col1:
        termo_busca = st.text_input(
            "Digite o termo de busca", placeholder="Ex: arroz")

    with col2:
        tipo_busca = st.selectbox("Buscar por", ["Nome", "Categoria"])

    if termo_busca:
        encontrados = []

        for i, produto in enumerate(st.session_state.lista_produtos):
            if tipo_busca == "Nome" and termo_busca.lower() in produto.nome.lower():
                encontrados.append((i, produto))
            elif tipo_busca == "Categoria" and termo_busca.lower() in produto.categoria.value.lower():
                encontrados.append((i, produto))

        if encontrados:
            st.success(f"🔍 Encontrados {len(encontrados)} produto(s):")
            for i, produto in encontrados:
                display_produto_card(produto, i, key_prefix="search_")
        else:
            st.warning("❌ Nenhum produto encontrado!")


def mostrar_estatisticas():
    """Interface para mostrar estatísticas."""
    st.subheader("📈 Estatísticas da Lista de Compras")

    if st.session_state.lista_produtos.is_empty():
        st.info("📝 Lista de compras vazia! Adicione alguns produtos para ver estatísticas.")
        return

    # Dados para análise
    produtos_data = []
    for produto in st.session_state.lista_produtos:
        produtos_data.append({
            'nome': produto.nome,
            'preco': produto.preco,
            'categoria': produto.categoria.value
        })

    df = pd.DataFrame(produtos_data)

    # Métricas principais
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total de Itens", len(df))

    with col2:
        st.metric("Valor Total", f"R$ {df['preco'].sum():.2f}")

    with col3:
        st.metric("Valor Médio", f"R$ {df['preco'].mean():.2f}")

    with col4:
        st.metric("Valor Máximo", f"R$ {df['preco'].max():.2f}")

    st.divider()

    # Gráficos
    col1, col2 = st.columns(2)

    with col1:
        # Gráfico de pizza por categoria
        categoria_counts = df['categoria'].value_counts()
        fig_pizza = px.pie(
            values=categoria_counts.values,
            names=categoria_counts.index,
            title="Distribuição por Categoria",
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig_pizza.update_traces(textposition='inside',
                                textinfo='percent+label')
        st.plotly_chart(fig_pizza, use_container_width=True)

    with col2:
        # Gráfico de barras por categoria (valor)
        categoria_preco = df.groupby('categoria')['preco'].sum().reset_index()
        fig_barras = px.bar(
            categoria_preco,
            x='categoria',
            y='preco',
            title="Valor Total por Categoria",
            color='categoria',
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig_barras.update_layout(
            xaxis_title="Categoria", yaxis_title="Valor (R$)")
        st.plotly_chart(fig_barras, use_container_width=True)

    # Gráfico de dispersão preço vs categoria
    fig_scatter = px.scatter(
        df,
        x='categoria',
        y='preco',
        color='categoria',
        size='preco',
        hover_data=['nome'],
        title="Distribuição de Preços por Categoria",
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    fig_scatter.update_layout(xaxis_title="Categoria",
                              yaxis_title="Preço (R$)")
    st.plotly_chart(fig_scatter, use_container_width=True)

    # Tabela detalhada
    st.subheader("📋 Tabela Detalhada")
    df_display = df.copy()
    df_display['preco'] = df_display['preco'].apply(lambda x: f"R$ {x:.2f}")
    df_display.columns = ['Nome', 'Preço', 'Categoria']
    st.dataframe(df_display, use_container_width=True)


def sidebar_actions():
    """Ações da barra lateral."""
    st.sidebar.title("🛠️ Ações")

    # Limpar lista
    if st.sidebar.button("🧹 Limpar Lista de Compras", type="secondary"):
        if not st.session_state.lista_produtos.is_empty():
            st.session_state.lista_produtos.clear()
            st.sidebar.success("✅ Lista de compras limpa!")
            st.rerun()
        else:
            st.sidebar.info("📝 Lista de compras já está vazia!")

    # Exportar dados
    if not st.session_state.lista_produtos.is_empty():
        produtos_data = []
        for produto in st.session_state.lista_produtos:
            produtos_data.append(produto.to_dict())

        df = pd.DataFrame(produtos_data)
        csv = df.to_csv(index=False)

        st.sidebar.download_button(
            label="📥 Exportar CSV",
            data=csv,
            file_name="lista_compras.csv",
            mime="text/csv"
        )

    st.sidebar.divider()

    # Informações do projeto
    st.sidebar.subheader("ℹ️ Sobre o Projeto")
    st.sidebar.markdown("""
    **🛒 Lista de Compras**
    
    Implementado com:
    - **TADs**: Produto e LinkedList
    - **Algoritmos**: Insertion Sort, Quick Sort, Merge Sort
    - **Interface**: Streamlit Web App
    
    **Categorias:**
    - 🧽 Limpeza
    - 🍎 Alimentos  
    - 👕 Vestuário
    """)


def main():
    """Função principal da aplicação Streamlit."""
    initialize_session_state()

    # Cabeçalho principal
    st.markdown('<h1 class="main-header">🛒 Lista de Compras</h1>',
                unsafe_allow_html=True)

    # Exibir mensagem de confirmação se existir
    if st.session_state.mensagem_confirmacao:
        if st.session_state.mensagem_confirmacao['tipo'] == 'sucesso':
            st.success(st.session_state.mensagem_confirmacao['mensagem'])
        elif st.session_state.mensagem_confirmacao['tipo'] == 'erro':
            st.error(st.session_state.mensagem_confirmacao['mensagem'])
        elif st.session_state.mensagem_confirmacao['tipo'] == 'aviso':
            st.warning(st.session_state.mensagem_confirmacao['mensagem'])
        # Limpar mensagem após exibir
        st.session_state.mensagem_confirmacao = None

    # Barra lateral
    sidebar_actions()

    # Menu principal
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📝 Lista de Compras", "➕ Adicionar", "🔍 Buscar", "📈 Estatísticas", "ℹ️ Sobre"
    ])

    with tab1:
        listar_produtos()
        if st.session_state.produto_editando is not None:
            st.divider()
            editar_produto()

    with tab2:
        adicionar_produto()

    with tab3:
        buscar_produtos()

    with tab4:
        mostrar_estatisticas()

    with tab5:
        st.markdown("""
        ## 🛒 Lista de Compras
        
        ### 📚 Características Técnicas
        
        **Tipos Abstratos de Dados (TADs):**
        - **Produto**: Classe com nome, preço e categoria
        - **LinkedList**: Lista encadeada genérica com operações CRUD
        
        **Algoritmos de Ordenação:**
        - **Insertion Sort**: Por nome (case-insensitive, estável)
        - **Quick Sort**: Por preço (estável)  
        - **Merge Sort**: Por categoria (estável)
        
        **Funcionalidades:**
        - ✅ Adicionar, editar e remover produtos
        - ✅ Ordenação por diferentes critérios
        - ✅ Busca por nome ou categoria
        - ✅ Estatísticas e visualizações
        - ✅ Exportação de dados
        
        **Tecnologias:**
        - 🐍 Python 3.7+
        - 🌐 Streamlit (Interface Web)
        - 📊 Plotly (Gráficos)
        - 🐼 Pandas (Análise de Dados)
        
        ### 🎯 Como Usar
        
        1. **Adicionar Produtos**: Use a aba "➕ Adicionar" para incluir novos itens
        2. **Visualizar Lista**: A aba "📝 Lista de Compras" mostra todos os produtos
        3. **Ordenar**: Use "📊 Ordenar" para organizar por nome, preço ou categoria
        4. **Buscar**: Encontre produtos específicos na aba "🔍 Buscar"
        5. **Analisar**: Veja estatísticas e gráficos na aba "📈 Estatísticas"
        
        ### 🔧 Desenvolvido para AED I
        
        Este projeto foi desenvolvido seguindo as especificações técnicas de 
        Algoritmos e Estruturas de Dados I, implementando TADs e algoritmos 
        de ordenação com interface web moderna.
        """)


if __name__ == "__main__":
    main()
