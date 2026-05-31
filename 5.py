"""Дано число K (> 0) и ссылки A1 и A2 на первый и последний элементы не пустого двусвязного списка.
Осуществить циклический сдвиг элементов списка на K позиций назад(т. е. в направлении от конца к началу списка)
и вывести ссылки на первый и последний элементы полученного списка.
Для выполнения циклического сдвига преобразовать исходный список в циклический (Преобразовать список в циклический,
записав в свойство Next последнего элемента списка ссылку на его первый элемент,
а в свойство Prev первого элемента — ссылку на последний элемент.),
после чего «разорвать» его в позиции, соответствующей данному значению K.
Новые объекты типа Node не создавать"""

from typing import Optional


class Node:
    """Узел двусвязного списка."""

    def __init__(self, data: int) -> None:
        self.data: int = data
        self.next: Optional["Node"] = None
        self.prev: Optional["Node"] = None


class DoublyLinkedList:
    """Двусвязный линейный список."""

    def __init__(self) -> None:
        self._head: Optional[Node] = None
        self._tail: Optional[Node] = None

    def append(self, data: int) -> None:
        """Добавляет новый узел в конец списка."""
        new_node = Node(data)
        if self._tail is None:
            self._head = self._tail = new_node
            return
        self._tail.next = new_node
        new_node.prev = self._tail
        self._tail = new_node

    def shift_backward(self, k: int) -> None:
        """Сдвигает элементы списка на k позиций назад без создания новых узлов."""
        if k <= 0 or self._head is None or self._head is self._tail:
            return

        # Преобразуем список в циклический
        self._tail.next = self._head
        self._head.prev = self._tail

        # Перемещаем указатель головы на k позиций назад
        for _ in range(k):
            self._head = self._head.prev

        # Обновляем хвост и разрываем цикличность
        self._tail = self._head.prev
        self._tail.next = None
        self._head.prev = None

    def get_head(self) -> Optional[Node]:
        """Возвращает ссылку на начало списка."""
        return self._head

    def get_tail(self) -> Optional[Node]:
        """Возвращает ссылку на конец списка."""
        return self._tail

    def __str__(self) -> str:
        """Возвращает строковое представление элементов списка."""
        if self._head is None:
            return "Пустой список"
        parts = []
        curr = self._head
        while curr is not None:
            parts.append(str(curr.data))
            curr = curr.next
        return " -> ".join(parts)


def main() -> None:
    """Точка входа в программу."""
    try:
        raw = input("Введите элементы списка через пробел: ")
        values = [int(x) for x in raw.split()]
        if not values:
            raise ValueError("Список не должен быть пустым.")

        k = int(input("Введите число K (> 0): "))
        if k <= 0:
            raise ValueError("Число K должно быть больше нуля.")

        dll = DoublyLinkedList()
        for val in values:
            dll.append(val)

        print(f"Исходный список: {dll}")

        dll.shift_backward(k)

        print(f"Список после сдвига на {k} позиций: {dll}")
        print(f"Ссылка на первый элемент: {dll.get_head()}")
        print(f"Ссылка на последний элемент: {dll.get_tail()}")
    except ValueError as err:
        print(f"Ошибка ввода: {err}")


if __name__ == "__main__":
    main()