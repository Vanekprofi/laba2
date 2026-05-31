'''Даны ссылки A1 и A2 на барьерный и текущий элементы двусвязного списка(о списке с барьерным элементом см. задание Dynamic70).
Также дано число N(>0) и набор из N чисел. Описать класс IntListB, содержащий следующие члены:
закрытые поля barrier и current типа Node (барьерный и текущий элементы списка);
конструктор с параметрами aBarrier и aCurrent — барьерным и текущим элементами существующего списка;
процедура InsertLast(D), которая добавляет новый элемент со значением D в конец списка
(D — входной параметр целого типа, добавленный элемент становится текущим);
 процедура Put (без параметров), которая выводит ссылку на поле current, используя метод Put класса PT.
С помощью метода InsertLast добавить в конец исходного списка данный набор чисел(в том же порядке)
и вывести ссылку на текущий элемент полученного списка, используя для этого метод Put класса IntListB.
'''

from typing import Optional


class Node:
    """Узел двусвязного списка."""

    def __init__(self, data: Optional[int] = None, next_node: Optional["Node"] = None, prev_node: Optional["Node"] = None) -> None:
        self.data: Optional[int] = data
        self.next: Optional[Node] = next_node
        self.prev: Optional[Node] = prev_node


class PT:
    """Вспомогательный класс для вывода ссылок на объекты."""

    def put(self, obj: Optional[Node]) -> None:
        """Выводит строковое представление ссылки на переданный объект."""
        print(f"Ссылка на текущий элемент: {obj}")


class IntListB:
    """Двусвязный список с барьерным элементом."""

    def __init__(self, a_barrier: Optional[Node], a_current: Optional[Node]) -> None:
        self._barrier: Optional[Node] = a_barrier
        self._current: Optional[Node] = a_current

    def insert_last(self, value: int) -> None:
        """Добавляет элемент в конец списка и обновляет текущий указатель."""
        if self._barrier is None:
            return

        new_node = Node(value)
        new_node.prev = self._barrier.prev
        new_node.next = self._barrier
        if self._barrier.prev:
            self._barrier.prev.next = new_node
        self._barrier.prev = new_node
        self._current = new_node

    def put(self) -> None:
        """Выводит ссылку на текущий элемент через экземпляр класса PT."""
        pt = PT()
        pt.put(self._current)

    def __str__(self) -> str:
        """Возвращает строковое представление элементов списка."""
        if self._barrier is None or self._barrier.next == self._barrier:
            return "Пустой список"
        parts = []
        curr = self._barrier.next
        while curr is not None and curr != self._barrier:
            parts.append(str(curr.data))
            curr = curr.next
        return " -> ".join(parts)


def main() -> None:
    """Точка входа в программу."""
    try:
        # Инициализация барьерного элемента и начального списка (по условию)
        barrier = Node()
        node1 = Node(5)
        node2 = Node(15)

        barrier.next = node1
        node1.prev = barrier
        node1.next = node2
        node2.prev = node1
        node2.next = barrier
        barrier.prev = node2

        current = node2
        lst = IntListB(barrier, current)

        print(f"Исходный список: {lst}")

        n = int(input("Введите число N (> 0): "))
        if n <= 0:
            raise ValueError("Число N должно быть больше нуля.")

        print("Введите набор чисел:")
        for _ in range(n):
            val = int(input("Значение: "))
            lst.insert_last(val)

        print(f"Список после добавления: {lst}")
        lst.put()

    except ValueError as err:
        print(f"Ошибка ввода: {err}")


if __name__ == "__main__":
    main()