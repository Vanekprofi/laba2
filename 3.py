"""
Дан односвязный линейный список и указатель на голову списка P1. Необходимо
вывести элементы списка, перечисляя их от последнего к первому.
"""

from random import randint
from typing import Optional


class Node:
    """Узел односвязного списка."""

    def __init__(self, data: int) -> None:
        self.data: int = data
        self.next: Optional["Node"] = None

    def __str__(self) -> str:
        return str(self.data)


class LinkedList:
    """Односвязный линейный список."""

    def __init__(self) -> None:
        self._head: Optional[Node] = None

    def append(self, data: int) -> None:
        """Добавляет новый узел в конец списка."""
        new_node = Node(data)
        if self._head is None:
            self._head = new_node
            return
        current = self._head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def get_head(self) -> Optional[Node]:
        """Возвращает ссылку на голову списка."""
        return self._head


def print_reversed(node: Optional[Node]) -> None:
    """Рекурсивно выводит элементы списка от последнего к первому."""
    if node is None:
        return
    print_reversed(node.next)
    print(node.data, end=" ")


def main() -> None:
    """Точка входа в программу."""
    try:
        n = int(input("Введите количество элементов списка: "))
        if n <= 0:
            raise ValueError("Количество элементов должно быть больше нуля.")

        lst = LinkedList()
        for _ in range(n):
            lst.append(randint(1, 10))

        print("Элементы списка:", end=" ")
        current = lst.get_head()
        while current is not None:
            print(current.data, end=" ")
            current = current.next
        print()

        print("Элементы списка в обратном порядке:", end=" ")
        print_reversed(lst.get_head())
        print()
    except ValueError as err:
        print(f"Ошибка ввода: {err}")


if __name__ == "__main__":
    main()