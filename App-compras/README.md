# Gerenciador de Lista de Compras

Um projeto Python completo para gerenciar listas de compras implementado com Tipos Abstratos de Dados (TADs) e algoritmos de ordenação, com interface web moderna usando Streamlit.

## 📋 Características

- **TAD Produto**: Representa itens com nome, preço e categoria
- **TAD LinkedList**: Lista encadeada genérica com operações CRUD completas
- **Algoritmos de Ordenação**: Insertion Sort, Quick Sort e Merge Sort
- **Interface Web**: Aplicação Streamlit moderna e responsiva
- **Visualizações**: Gráficos interativos com Plotly
- **Categorias**: Limpeza, Alimentos e Vestuário

## 🏗️ Estrutura do Projeto

```
App-compras/
├── tads/                    # Tipos Abstratos de Dados
│   ├── __init__.py
│   ├── produto.py          # Classe Produto
│   └── linked_list.py     # LinkedList genérica
├── app/                    # Aplicação principal
│   ├── __init__.py
│   ├── main.py            # Interface CLI (terminal)
│   └── streamlit_app.py   # Interface Web
├── .streamlit/             # Configurações do Streamlit
│   └── config.toml
├── run.py                  # Script de inicialização
├── demo.py                 # Demonstração dos TADs
├── README.md
├── requirements.txt
└── .gitignore
```

## 🚀 Instalação e Execução

### Pré-requisitos
- Python 3.7 ou superior

### Instalação
1. Clone ou baixe o projeto
2. Navegue até o diretório do projeto:
   ```bash
   cd App-compras
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

### Execução

#### Opção 1: Script de Inicialização (Mais Fácil)
```bash
python run.py
```
Este script permite escolher entre interface web ou terminal.

#### Opção 2: Execução Direta

**Interface Web (Recomendado)**
```bash
streamlit run app/streamlit_app.py
```
A aplicação será aberta automaticamente no seu navegador em `http://localhost:8501`

**Interface de Terminal**
```bash
python app/main.py
```

#### Demonstração dos TADs
```bash
python demo.py
```
Este script demonstra o uso de todos os TADs e algoritmos implementados.

## 📚 TADs Implementados

### 1. Produto
- **Atributos**: nome (str), preço (float), categoria (Enum)
- **Validações**: Nome não vazio, preço não negativo, categoria válida
- **Métodos**: `to_dict()`, `from_dict()`, comparações

### 2. LinkedList
- **Operações CRUD**: `append()`, `prepend()`, `insert_at()`, `remove_at()`, `get()`, `set()`
- **Métodos auxiliares**: `to_list()`, `from_iterable()`, `clear()`, `len()`, `__iter__()`
- **Reordenação**: `move_up()`, `move_down()`
- **Algoritmos de ordenação**:
  - **Insertion Sort**: Por nome (case-insensitive, estável)
  - **Quick Sort**: Por preço (estável)
  - **Merge Sort**: Por categoria (estável)

## 🎯 Funcionalidades

### Interface Web (Streamlit)
1. **📝 Lista** - Visualiza todos os produtos com métricas
2. **➕ Adicionar** - Adiciona novos produtos com formulário
3. **📊 Ordenar** - Aplica algoritmos de ordenação
4. **🔍 Buscar** - Busca produtos por nome ou categoria
5. **📈 Estatísticas** - Gráficos e análises interativas
6. **ℹ️ Sobre** - Informações do projeto

### Interface Terminal
1. **📝 Listar produtos** - Exibe todos os produtos com total
2. **➕ Adicionar produto** - Adiciona novo item à lista
3. **✏️ Editar produto** - Modifica produto existente
4. **🗑️ Remover produto** - Remove item da lista
5. **🔄 Mover produto** - Reordena itens na lista
6. **📊 Ordenar produtos** - Aplica algoritmos de ordenação
7. **🔍 Buscar produtos** - Busca por nome ou categoria
8. **📈 Estatísticas** - Mostra resumo da lista
9. **🧹 Limpar lista** - Remove todos os itens

### Categorias Disponíveis
- **Limpeza**: Produtos de higiene e limpeza
- **Alimentos**: Comidas e bebidas
- **Vestuário**: Roupas e acessórios

## 🔧 Algoritmos de Ordenação

### Insertion Sort (Por Nome)
- **Complexidade**: O(n²) tempo, O(1) espaço
- **Características**: Estável, case-insensitive
- **Uso**: Ordenação alfabética por nome

### Quick Sort (Por Preço)
- **Complexidade**: O(n log n) tempo médio, O(n²) pior caso, O(log n) espaço
- **Características**: Estável, particionamento eficiente
- **Uso**: Ordenação numérica por preço

### Merge Sort (Por Categoria)
- **Complexidade**: O(n log n) tempo, O(n) espaço
- **Características**: Estável, sempre eficiente
- **Uso**: Ordenação por categoria

## 🌐 Interface Web

A aplicação Streamlit oferece uma interface moderna e intuitiva com:

- **Design Responsivo**: Adapta-se a diferentes tamanhos de tela
- **Gráficos Interativos**: Visualizações com Plotly
- **Formulários Intuitivos**: Adição e edição de produtos
- **Navegação por Abas**: Organização clara das funcionalidades
- **Métricas em Tempo Real**: Estatísticas atualizadas automaticamente
- **Exportação de Dados**: Download em formato CSV

### Recursos Visuais
- 📊 Gráfico de pizza por categoria
- 📈 Gráfico de barras com valores por categoria  
- 🔍 Gráfico de dispersão preço vs categoria
- 📋 Tabela detalhada dos produtos
- 💾 Exportação de dados

## 🧪 Exemplo de Uso

```python
from tads import Produto, Categoria, LinkedList

# Criar produtos
produto1 = Produto("Arroz", 5.50, Categoria.ALIMENTOS)
produto2 = Produto("Detergente", 3.20, Categoria.LIMPEZA)

# Criar lista
lista = LinkedList[Produto]()
lista.append(produto1)
lista.append(produto2)

# Ordenar por nome
lista.insertion_sort(key=lambda p: p.nome.lower())

# Ordenar por preço
lista.quick_sort(key=lambda p: p.preco)
```

## 📝 Notas Técnicas

- **Estabilidade**: Todos os algoritmos de ordenação são estáveis
- **Novos Nós**: Algoritmos criam novos nós em vez de reutilizar originais
- **Validação**: Entrada de dados validada com tratamento de erros
- **Interface Web**: Design responsivo com Streamlit
- **Visualizações**: Gráficos interativos com Plotly
- **Persistência**: Estado mantido durante a sessão

## 🐛 Tratamento de Erros

- Validação de entrada de dados
- Tratamento de índices inválidos
- Confirmação para operações destrutivas
- Mensagens de erro claras e informativas
- Interface web com feedback visual

## 📄 Licença

Este projeto foi desenvolvido como parte de um trabalho acadêmico de AED I (Algoritmos e Estruturas de Dados I).

## 👨‍💻 Desenvolvido por

Projeto desenvolvido seguindo as especificações técnicas de AED I para implementação de TADs e algoritmos de ordenação.
