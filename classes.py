# imports
from collections.abc import Generator, Callable

# classes
class Task:
    def __init__(self, name: str, marked: bool):
        self.name = name
        self.marked = marked

    def __str__(self) -> str:
        return f"[{'X' if self.marked else ' '}] {self.name}"

    def __len__(self) -> int:
        return len(str(self))


class Menu:
    def __init__(self, title: str):
        self.title = title
        self.items = []
        self._box_length = 0
        self._calibrate_box_length()

    def __str__(self) -> str:
        self._calibrate_box_length()
        lines = [
            "=" * self._box_length,
            f"||{self.title.center(self._box_length - 4)}||",
            "=" * self._box_length,
        ]
        for index, item in enumerate(self.items, start=1):
            padded_text = f'{index}. {str(item)}'.ljust(self._box_length - 6)
            lines.append(f"|| {padded_text} ||")
        lines.append("=" * self._box_length)
        return "\n".join(lines)

    def __len__(self) -> int:
        return len(self.items)

    def _calibrate_box_length(self) -> None:
        self._box_length = max(len(item) for item in self.items + [self.title]) + 15

    def append(self, name: str) -> None:
        self.items.append(name)


class TasksMenu(Menu):
    def __init__(self):
        super().__init__(title="Tasks")

    def __bool__(self) -> bool:
        return bool(self.items)

    def __getitem__(self, index: int) -> Task:
        return self.items[index]

    def __setitem__(self, index: int, item: Task) -> None:
        self.items[index] = item

    def __iter__(self) -> Generator:
        for task in self.items:
            yield task

    def append(self, name: str, marked: bool = False) -> None:
        self.items.append(Task(name, marked))

    def pop(self, index: int) -> Task:
        return self.items.pop(index)

    def reset(self) -> None:
        self.items = []

    def sort(self, key: Callable = lambda item: item.name, reverse: bool = False) -> None:
        self.items.sort(key=key, reverse=reverse)