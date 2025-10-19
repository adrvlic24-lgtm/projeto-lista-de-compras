"""
Classe Produto para representar itens da lista de compras.
Implementa um TAD (Tipo Abstrato de Dados) para produtos.
"""

from enum import Enum
from typing import Union


class Categoria(Enum):
    """Enumeração para categorias de produtos."""
    LIMPEZA = "limpeza"
    ALIMENTOS = "alimentos"
    VESTUARIO = "vestuário"


class Produto:
    """
    Classe que representa um produto na lista de compras.

    Atributos:
        nome (str): Nome do produto
        preco (float): Preço do produto em reais
        categoria (Categoria): Categoria do produto
    """

    def __init__(self, nome: str, preco: float, categoria: Union[Categoria, str]):
        """
        Inicializa um novo produto.

        Args:
            nome (str): Nome do produto
            preco (float): Preço do produto em reais
            categoria (Union[Categoria, str]): Categoria do produto
        """
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("Nome deve ser uma string não vazia")

        if not isinstance(preco, (int, float)) or preco < 0:
            raise ValueError("Preço deve ser um número não negativo")

        # Converte string para enum se necessário
        if isinstance(categoria, str):
            try:
                categoria = Categoria(categoria.lower())
            except ValueError:
                raise ValueError(
                    f"Categoria '{categoria}' não é válida. Use: {[c.value for c in Categoria]}")

        if not isinstance(categoria, Categoria):
            raise ValueError("Categoria deve ser uma instância de Categoria")

        self._nome = nome.strip()
        self._preco = float(preco)
        self._categoria = categoria

    @property
    def nome(self) -> str:
        """Retorna o nome do produto."""
        return self._nome

    @property
    def preco(self) -> float:
        """Retorna o preço do produto."""
        return self._preco

    @property
    def categoria(self) -> Categoria:
        """Retorna a categoria do produto."""
        return self._categoria

    def __str__(self) -> str:
        """Representação string do produto."""
        return f"{self._nome} - R$ {self._preco:.2f} ({self._categoria.value})"

    def __repr__(self) -> str:
        """Representação detalhada do produto."""
        return f"Produto(nome='{self._nome}', preco={self._preco}, categoria={self._categoria})"

    def __eq__(self, other) -> bool:
        """Verifica se dois produtos são iguais."""
        if not isinstance(other, Produto):
            return False
        return (self._nome.lower() == other._nome.lower() and
                self._preco == other._preco and
                self._categoria == other._categoria)

    def __hash__(self) -> int:
        """Retorna hash do produto."""
        return hash((self._nome.lower(), self._preco, self._categoria))

    def to_dict(self) -> dict:
        """Converte o produto para dicionário."""
        return {
            'nome': self._nome,
            'preco': self._preco,
            'categoria': self._categoria.value
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Produto':
        """Cria um produto a partir de um dicionário."""
        return cls(
            nome=data['nome'],
            preco=data['preco'],
            categoria=data['categoria']
        )
