'''ListWork59. Дан односвязный линейный список и указатель на голову списка P1.
 Необходимо вставить значение M
 после каждого K-го элемента списка и вывести ссылку на последний элемент полученного списка P2.'''

from typing import Optional


class Node:
    """Узел односвязного списка."""

    def __init__(self, data: int) -> None:
        self.data: int = data
        self.next: Optional["Node"] = None


def insert_after_kth(head: Optional[Node], k: int, m: int) -> Optional[Node]:
    """Вставляет значение m после каждого k-го элемента и возвращает ссылку на последний узел."""
    if k <= 0:
        raise ValueError("Параметр k должен быть больше нуля.")

    current = head
    last_node = head
    count = 0

    while current is not None:
        count += 1
        if count % k == 0:
            new_node = Node(m)
            new_node.next = current.next
            current.next = new_node
            last_node = new_node
            current = new_node.next
        else:
            last_node = current
            current = current.next

    return last_node


def build_list(values: list[int]) -> Optional[Node]:
    """Создаёт односвязный список из переданной последовательности чисел."""
    if not values:
        return None
    head = Node(values[0])
    current = head
    for val in values[1:]:
        current.next = Node(val)
        current = current.next
    return head


def format_list(head: Optional[Node]) -> str:
    """Возвращает строковое представление списка для вывода в консоль."""
    if head is None:
        return "Пустой список"
    parts = []
    current = head
    while current is not None:
        parts.append(str(current.data))
        current = current.next
    return " -> ".join(parts) + " -> None"


def main() -> None:
    """Точка входа в программу."""
    try:
        raw = input("Введите элементы списка через пробел: ")
        values = [int(x) for x in raw.split()]
        k = int(input("Введите K (период вставки): "))
        m = int(input("Введите M (вставляемое значение): "))

        head = build_list(values)
        print(f"Исходный список: {format_list(head)}")

        last_node = insert_after_kth(head, k, m)
        print(f"Изменённый список: {format_list(head)}")
        print(f"Ссылка на последний элемент: {last_node}")
    except ValueError as err:
        print(f"Ошибка ввода: {err}")


if __name__ == "__main__":
    main()