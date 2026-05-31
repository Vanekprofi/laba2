'''
Dynamic23. Даны две непустые очереди;
начало и конец первой равны A1 и A2, авторой—A3 и A4.
Перемещать элементы из начала первой очереди в конец второй,
пока значение начального элемента первой очереди не станет четным
(если первая очередь несодержитчетных элементов,
то переместить из первой очереди во вторую все элементы).
Вывести новые ссылки на начало и конец первой,
а затем второй очереди (для пустой очередидваждывывести null).
Новые объекты типа Node не создавать.
'''

from typing import Optional


class Node:
    """Узел односвязного списка."""

    def __init__(self, data: int) -> None:
        self.data: int = data
        self.next: Optional["Node"] = None


class Queue:
    """Очередь, реализованная на основе односвязного списка."""

    def __init__(self) -> None:
        self._head: Optional[Node] = None
        self._tail: Optional[Node] = None

    def enqueue_node(self, node: Node) -> None:
        """Присоединяет существующий узел в конец очереди без создания нового."""
        if self._tail:
            self._tail.next = node
        else:
            self._head = node
        self._tail = node

    def dequeue(self) -> Optional[Node]:
        """Извлекает и возвращает узел из начала очереди."""
        if self._head is None:
            return None
        removed = self._head
        self._head = self._head.next
        if self._head is None:
            self._tail = None
        return removed

    def is_empty(self) -> bool:
        """Проверяет, пуста ли очередь."""
        return self._head is None

    def get_head(self) -> Optional[Node]:
        """Возвращает ссылку на начало очереди."""
        return self._head

    def get_tail(self) -> Optional[Node]:
        """Возвращает ссылку на конец очереди."""
        return self._tail


def transfer_until_even(queue1: Queue, queue2: Queue) -> None:
    """Перемещает узлы из первой очереди во вторую до первого чётного числа."""
    while not queue1.is_empty():
        head = queue1.get_head()
        if head is None or head.data % 2 == 0:
            break
        node = queue1.dequeue()
        if node:
            queue2.enqueue_node(node)


def read_queue(prompt: str) -> Queue:
    """Считывает размер и элементы очереди из ввода пользователя."""
    queue = Queue()
    try:
        count = int(input(prompt))
        if count <= 0:
            raise ValueError("Размер очереди должен быть больше нуля.")
        for i in range(1, count + 1):
            value = int(input(f"Элемент {i}: "))
            queue.enqueue_node(Node(value))
    except ValueError as err:
        raise ValueError("Ошибка формата числа.") from err
    return queue


def print_queue_refs(queue: Queue, name: str) -> None:
    """Выводит ссылки на начало и конец указанной очереди."""
    head = queue.get_head()
    tail = queue.get_tail()
    head_repr = head if head is not None else "null"
    tail_repr = tail if tail is not None else "null"
    print(f"{name}:")
    print(f"  Начало: {head_repr}")
    print(f"  Конец:  {tail_repr}")


def main() -> None:
    """Точка входа в программу. Обрабатывает ввод и выводит результат."""
    try:
        q1 = read_queue("Введите количество элементов первой очереди: ")
        q2 = read_queue("Введите количество элементов второй очереди: ")
        transfer_until_even(q1, q2)
        print("\nРезультат:")
        print_queue_refs(q1, "Первая очередь")
        print_queue_refs(q2, "Вторая очередь")
    except ValueError as err:
        print(f"Ошибка ввода данных: {err}")


if __name__ == "__main__":
    main()