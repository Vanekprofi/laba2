'''Дано число N (> 0) и набор из N чисел. Создать стек,
содержащий исходные числа(последнее число будет вершиной стека), и вывести ссылку на его вершину'''
class Stack:
    """Реализация стека на основе встроенного списка."""

    def __init__(self) -> None:
        self._items: list[int] = []

    def push(self, item: int) -> None:
        """Добавляет элемент на вершину стека."""
        self._items.append(item)

    def peek(self) -> int | None:
        """Возвращает элемент на вершине стека без удаления.
        Если стек пуст, возвращает None.
        """
        if self.is_empty():
            return None
        return self._items[-1]

    def is_empty(self) -> bool:
        """Проверяет, пуст ли стек."""
        return len(self._items) == 0


def create_stack_and_get_top(n: int, numbers: list[int]) -> int | None:
    """Создаёт стек из переданного набора чисел и возвращает значение на вершине."""
    stack = Stack()
    for number in numbers:
        stack.push(number)
    return stack.peek()


def main() -> None:
    try:
        n = int(input("Введите число N (> 0): "))
        if n <= 0:
            raise ValueError("Число N должно быть больше 0.")

        numbers: list[int] = []
        for i in range(1, n + 1):
            num = int(input(f"Введите число {i}: "))
            numbers.append(num)

        top_value = create_stack_and_get_top(n, numbers)
        print(f"Значение на вершине стека: {top_value}")
    except ValueError as e:
        print(f"Ошибка ввода: {e}")


if __name__ == "__main__":
    main()