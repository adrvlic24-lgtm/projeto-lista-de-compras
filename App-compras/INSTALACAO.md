# Guia de Instalação e Execução

## ✅ Erro Corrigido!

O erro de importação foi corrigido. O problema era que a importação dos TADs estava sendo feita antes de adicionar o diretório pai ao path do Python.

## 🚀 Como Executar o Projeto

### Opção 1: Interface Web (Recomendado)

1. **Instalar dependências:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Executar aplicação web:**
   ```bash
   streamlit run app/streamlit_app.py
   ```

3. **Acessar no navegador:**
   - A aplicação será aberta automaticamente em `http://localhost:8501`

### Opção 2: Interface Terminal

```bash
python app/main.py
```

### Opção 3: Script de Inicialização

```bash
python run.py
```

### Opção 4: Demonstração dos TADs

```bash
python demo.py
```

## 📦 Dependências Necessárias

- **streamlit>=1.28.0** - Interface web
- **pandas>=1.5.0** - Análise de dados
- **plotly>=5.15.0** - Gráficos interativos

## 🔧 Solução de Problemas

### Erro de Importação
Se ainda houver problemas de importação, execute:
```bash
python -c "import sys; sys.path.append('.'); from tads import Produto, Categoria, LinkedList; print('TADs funcionando!')"
```

### Erro de Codificação (Windows)
Se houver problemas com emojis no Windows, use a interface web que funciona melhor.

### Dependências Não Instaladas
Se o Streamlit não estiver instalado:
```bash
pip install streamlit pandas plotly
```

## ✅ Status do Projeto

- ✅ **TADs Implementados**: Produto e LinkedList
- ✅ **Algoritmos de Ordenação**: Insertion Sort, Quick Sort, Merge Sort
- ✅ **Interface Web**: Streamlit com gráficos interativos
- ✅ **Interface Terminal**: Menu completo
- ✅ **Erro de Importação**: Corrigido
- ✅ **Testado**: Funcionando corretamente

O projeto está pronto para uso! 🎉


