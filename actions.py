# imports
from classes import Menu, TasksMenu


# constants
EXIT_INPUT = "EXIT"


# functions
def invalid_input(max_n: int) -> str:
    return f"ERROR: Invalid Input\nPlease enter an INTEGER between 1 and {max_n} inclusive."


def ask_user(prompt: str) -> bool:
    answer = input(prompt + " (Y/-): ").upper()
    return answer in {"Y", "YES"}


def confirm_unsaved(unsaved_changes: bool, description: str) -> bool:
    if not unsaved_changes:
        return True
    print("WARNING: You have unsaved changes.")
    return ask_user(f"Do you want to {description} without saving?")


def view_tasks(tasks: TasksMenu) -> bool:
    print("Viewing tasks...")
    if not tasks:
        print("No Tasks.")
        return False
    print(tasks)
    return True


def add_task(tasks: TasksMenu) -> bool:
    print("Adding a new task...")
    task = input(f"Enter Task ('{EXIT_INPUT}' to exit): ")
    if task == EXIT_INPUT:
        print("Exiting...")
        return False

    tasks.append(task)
    print("Task added.")
    return True


def toggle_task(tasks: TasksMenu) -> bool:
    if not view_tasks(tasks):
        return False

    print("TIP: [ ] = pending, [X] = done")
    while True:
        choice = input(f"\nWhich task to mark/unmark ('{EXIT_INPUT}' to exit)? ")
        if choice == EXIT_INPUT:
            print("Exiting...")
            return False

        try:
            task = tasks[int(choice) - 1]
        except (ValueError, IndexError):
            print("\n" + invalid_input(max_n=len(tasks)))
        else:
            task.marked = not task.marked
            print(f"({task.name}) was {'' if task.marked else 'un'}marked.\n")
            view_tasks(tasks)
            return True


def remove_task(tasks: TasksMenu) -> bool:
    if not view_tasks(tasks):
        return False

    while True:
        choice = input(f"\nWhich task to remove ('{EXIT_INPUT}' to exit)? ")
        if choice == EXIT_INPUT:
            print("Exiting...")
            return False

        try:
            task = tasks.pop(int(choice) - 1)
        except (ValueError, IndexError):
            print("\n" + invalid_input(max_n=len(tasks)))
        else:
            print(f"({task.name}) was removed.\n")
            view_tasks(tasks)
            return True


def arrange_manually(tasks: TasksMenu) -> bool:
    while True:
        view_tasks(tasks)
        choice = input(f"\nEnter '<current> <new>' indexes ({EXIT_INPUT} to exit): ")
        print()
        if choice == EXIT_INPUT:
            print("Exiting...\n")
            return False

        try:
            from_index, to_index = map(int, choice.split())
            tasks[from_index - 1], tasks[to_index - 1] = tasks[to_index - 1], tasks[from_index - 1]
        except (ValueError, IndexError):
            print("ERROR: Invalid Input\n" +
                  f"Please enter two INTEGERS between 1 and {len(tasks)} inclusive, separated by a space.\n")


def sort_tasks(tasks: TasksMenu) -> bool:
    if not view_tasks(tasks):
        return False

    sorter_menu = Menu(title="Sorter")
    options = [
        "Swap Manually",    # 1
        "Sort by Name: Ascending",  # 2
        "Sort by Name: Descending", # 3
        "Sort by Marked: True",     # 4
        "Sort by Marked: False",    # 5
        "Exit Sorter"       # 6
    ]
    for option in options:
        sorter_menu.append(option)
    made_changes = False

    while True:
        print(f"\n{sorter_menu}\n")
        choice = input("Enter your choice: ")
        print()

        if choice in "2345":
            made_changes = True

        match choice:
            case "1":
                if arrange_manually(tasks):
                    made_changes = True
            case "2":
                tasks.sort()
            case "3":
                tasks.sort(reverse=True)
            case "4":
                tasks.sort(key=lambda task: not task.marked)
            case "5":
                tasks.sort(key=lambda task: task.marked)
            case "6":
                print("Exiting...")
                break
            case _:
                print(invalid_input(max_n=len(options)))
        view_tasks(tasks)

    return made_changes
