"""
Implementação de uma LinkedList genérica com operações CRUD.
Inclui algoritmos de ordenação: Insertion Sort, Quick Sort e Merge Sort.
"""

from typing import TypeVar, Generic, Iterator, List, Optional, Callable, Any
import copy

T = TypeVar('T')


class Node(Generic[T]):
    """Nó da lista encadeada."""
    
    def __init__(self, data: T):
        self.data = data
        self.next: Optional['Node[T]'] = None
    
    def __str__(self) -> str:
        return str(self.data)


class LinkedList(Generic[T]):
    """
    Lista encadeada simples genérica com operações CRUD.
    Implementa algoritmos de ordenação estáveis.
    """
    
    def __init__(self):
        self._head: Optional[Node[T]] = None
        self._size: int = 0
    
    def __len__(self) -> int:
        """Retorna o tamanho da lista."""
        return self._size
    
    def __iter__(self) -> Iterator[T]:
        """Iterador sobre os elementos da lista."""
        current = self._head
        while current is not None:
            yield current.data
            current = current.next
    
    def __str__(self) -> str:
        """Representação string da lista."""
        if self._size == 0:
            return "[]"
        return f"[{', '.join(str(item) for item in self)}]"
    
    def __repr__(self) -> str:
        """Representação detalhada da lista."""
        return f"LinkedList({list(self)})"
    
    def is_empty(self) -> bool:
        """Verifica se a lista está vazia."""
        return self._size == 0
    
    def append(self, data: T) -> None:
        """
        Adiciona um elemento ao final da lista.
        
        Args:
            data (T): Dados a serem adicionados
        """
        new_node = Node(data)
        
        if self._head is None:
            self._head = new_node
        else:
            current = self._head
            while current.next is not None:
                current = current.next
            current.next = new_node
        
        self._size += 1
    
    def prepend(self, data: T) -> None:
        """
        Adiciona um elemento ao início da lista.
        
        Args:
            data (T): Dados a serem adicionados
        """
        new_node = Node(data)
        new_node.next = self._head
        self._head = new_node
        self._size += 1
    
    def insert_at(self, index: int, data: T) -> None:
        """
        Insere um elemento em uma posição específica.
        
        Args:
            index (int): Índice onde inserir
            data (T): Dados a serem inseridos
        """
        if index < 0 or index > self._size:
            raise IndexError("Índice fora dos limites da lista")
        
        if index == 0:
            self.prepend(data)
            return
        
        if index == self._size:
            self.append(data)
            return
        
        new_node = Node(data)
        current = self._head
        
        for _ in range(index - 1):
            current = current.next
        
        new_node.next = current.next
        current.next = new_node
        self._size += 1
    
    def remove_at(self, index: int) -> T:
        """
        Remove um elemento de uma posição específica.
        
        Args:
            index (int): Índice do elemento a remover
            
        Returns:
            T: Dados do elemento removido
        """
        if index < 0 or index >= self._size:
            raise IndexError("Índice fora dos limites da lista")
        
        if index == 0:
            data = self._head.data
            self._head = self._head.next
            self._size -= 1
            return data
        
        current = self._head
        for _ in range(index - 1):
            current = current.next
        
        data = current.next.data
        current.next = current.next.next
        self._size -= 1
        return data
    
    def get(self, index: int) -> T:
        """
        Obtém um elemento de uma posição específica.
        
        Args:
            index (int): Índice do elemento
            
        Returns:
            T: Dados do elemento
        """
        if index < 0 or index >= self._size:
            raise IndexError("Índice fora dos limites da lista")
        
        current = self._head
        for _ in range(index):
            current = current.next
        
        return current.data
    
    def set(self, index: int, data: T) -> None:
        """
        Define um elemento em uma posição específica.
        
        Args:
            index (int): Índice do elemento
            data (T): Novos dados
        """
        if index < 0 or index >= self._size:
            raise IndexError("Índice fora dos limites da lista")
        
        current = self._head
        for _ in range(index):
            current = current.next
        
        current.data = data
    
    def to_list(self) -> List[T]:
        """Converte a lista encadeada para uma lista Python."""
        return list(self)
    
    def from_iterable(self, iterable) -> None:
        """
        Preenche a lista com elementos de um iterável.
        
        Args:
            iterable: Iterável com os dados
        """
        self.clear()
        for item in iterable:
            self.append(item)
    
    def clear(self) -> None:
        """Remove todos os elementos da lista."""
        self._head = None
        self._size = 0
    
    def move_up(self, index: int) -> None:
        """
        Move um elemento uma posição para cima.
        
        Args:
            index (int): Índice do elemento a mover
        """
        if index <= 0 or index >= self._size:
            raise IndexError("Não é possível mover o elemento")
        
        # Remove o elemento da posição atual
        data = self.remove_at(index)
        # Insere na posição anterior
        self.insert_at(index - 1, data)
    
    def move_down(self, index: int) -> None:
        """
        Move um elemento uma posição para baixo.
        
        Args:
            index (int): Índice do elemento a mover
        """
        if index < 0 or index >= self._size - 1:
            raise IndexError("Não é possível mover o elemento")
        
        # Remove o elemento da posição atual
        data = self.remove_at(index)
        # Insere na próxima posição
        self.insert_at(index + 1, data)
    
    def _head_node(self) -> Optional[Node[T]]:
        """Retorna o nó cabeça da lista."""
        return self._head
    
    def _set_head_node(self, node: Optional[Node[T]]) -> None:
        """Define o nó cabeça da lista."""
        self._head = node
        # Recalcula o tamanho
        self._size = 0
        current = self._head
        while current is not None:
            self._size += 1
            current = current.next
    
    def insertion_sort(self, key: Callable[[T], Any] = None) -> None:
        """
        Ordena a lista usando Insertion Sort (estável).
        
        Args:
            key: Função para extrair a chave de ordenação
        """
        if self._size <= 1:
            return
        
        # Converte para lista para facilitar a ordenação
        items = self.to_list()
        
        # Insertion Sort
        for i in range(1, len(items)):
            current_item = items[i]
            current_key = key(current_item) if key else current_item
            
            j = i - 1
            while j >= 0:
                compare_key = key(items[j]) if key else items[j]
                if compare_key > current_key:
                    items[j + 1] = items[j]
                    j -= 1
                else:
                    break
            
            items[j + 1] = current_item
        
        # Reconstrói a lista encadeada
        self.clear()
        for item in items:
            self.append(item)
    
    def quick_sort(self, key: Callable[[T], Any] = None) -> None:
        """
        Ordena a lista usando Quick Sort (estável).
        
        Args:
            key: Função para extrair a chave de ordenação
        """
        if self._size <= 1:
            return
        
        items = self.to_list()
        self._quick_sort_recursive(items, 0, len(items) - 1, key)
        
        # Reconstrói a lista encadeada
        self.clear()
        for item in items:
            self.append(item)
    
    def _quick_sort_recursive(self, items: List[T], low: int, high: int, key: Callable[[T], Any] = None) -> None:
        """Implementação recursiva do Quick Sort."""
        if low < high:
            pivot_index = self._partition(items, low, high, key)
            self._quick_sort_recursive(items, low, pivot_index - 1, key)
            self._quick_sort_recursive(items, pivot_index + 1, high, key)
    
    def _partition(self, items: List[T], low: int, high: int, key: Callable[[T], Any] = None) -> int:
        """Particiona o array para o Quick Sort."""
        pivot = items[high]
        pivot_key = key(pivot) if key else pivot
        
        i = low - 1
        
        for j in range(low, high):
            current_key = key(items[j]) if key else items[j]
            if current_key <= pivot_key:
                i += 1
                items[i], items[j] = items[j], items[i]
        
        items[i + 1], items[high] = items[high], items[i + 1]
        return i + 1
    
    def merge_sort(self, key: Callable[[T], Any] = None) -> None:
        """
        Ordena a lista usando Merge Sort (estável).
        
        Args:
            key: Função para extrair a chave de ordenação
        """
        if self._size <= 1:
            return
        
        items = self.to_list()
        sorted_items = self._merge_sort_recursive(items, key)
        
        # Reconstrói a lista encadeada
        self.clear()
        for item in sorted_items:
            self.append(item)
    
    def _merge_sort_recursive(self, items: List[T], key: Callable[[T], Any] = None) -> List[T]:
        """Implementação recursiva do Merge Sort."""
        if len(items) <= 1:
            return items
        
        mid = len(items) // 2
        left = self._merge_sort_recursive(items[:mid], key)
        right = self._merge_sort_recursive(items[mid:], key)
        
        return self._merge(left, right, key)
    
    def _merge(self, left: List[T], right: List[T], key: Callable[[T], Any] = None) -> List[T]:
        """Mescla duas listas ordenadas."""
        result = []
        i = j = 0
        
        while i < len(left) and j < len(right):
            left_key = key(left[i]) if key else left[i]
            right_key = key(right[j]) if key else right[j]
            
            if left_key <= right_key:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        
        result.extend(left[i:])
        result.extend(right[j:])
        return result


