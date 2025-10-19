#!/usr/bin/env python3
"""
Script de inicialização para o Gerenciador de Lista de Compras.
Permite escolher entre interface web (Streamlit) ou terminal.
"""

import sys
import os
import subprocess
from pathlib import Path


def check_dependencies():
    """Verifica se as dependências estão instaladas."""
    try:
        import streamlit
        import pandas
        import plotly
        return True
    except ImportError as e:
        print(f"❌ Dependência não encontrada: {e}")
        print("📦 Execute: pip install -r requirements.txt")
        return False


def run_streamlit():
    """Executa a aplicação Streamlit."""
    if not check_dependencies():
        return False

    print("🌐 Iniciando aplicação web...")
    print("📱 A aplicação será aberta automaticamente no seu navegador")
    print("🔗 URL: http://localhost:8501")
    print("⏹️  Para parar, pressione Ctrl+C")
    print("-" * 50)

    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run",
            "app/streamlit_app.py",
            "--server.headless", "false"
        ])
    except KeyboardInterrupt:
        print("\n👋 Aplicação encerrada!")
    except Exception as e:
        print(f"❌ Erro ao executar Streamlit: {e}")
        return False

    return True


def run_terminal():
    """Executa a aplicação de terminal."""
    print("💻 Iniciando aplicação de terminal...")
    print("-" * 50)

    try:
        subprocess.run([sys.executable, "app/main.py"])
    except KeyboardInterrupt:
        print("\n👋 Aplicação encerrada!")
    except Exception as e:
        print(f"❌ Erro ao executar aplicação: {e}")
        return False

    return True


def main():
    """Função principal do script de inicialização."""
    print("🛒 GERENCIADOR DE LISTA DE COMPRAS")
    print("=" * 50)
    print("Escolha a interface desejada:")
    print("1. 🌐 Interface Web (Streamlit) - Recomendado")
    print("2. 💻 Interface Terminal")
    print("0. 🚪 Sair")
    print("=" * 50)

    while True:
        try:
            escolha = input("Digite sua escolha (0-2): ").strip()

            if escolha == "0":
                print("👋 Até logo!")
                break
            elif escolha == "1":
                if run_streamlit():
                    break
            elif escolha == "2":
                if run_terminal():
                    break
            else:
                print("❌ Opção inválida! Digite 0, 1 ou 2.")

        except KeyboardInterrupt:
            print("\n👋 Até logo!")
            break
        except Exception as e:
            print(f"❌ Erro inesperado: {e}")


if __name__ == "__main__":
    main()


