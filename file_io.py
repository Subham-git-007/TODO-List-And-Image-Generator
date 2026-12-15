# imports
import json

from pathlib import Path
from datetime import datetime
from classes import TasksMenu
from actions import EXIT_INPUT, invalid_input, ask_user

from make_image import tasks_image


# constants
RESERVED_CHARS = r'<>:"/\|?*'
RESERVED_NAMES = {'CON', 'PRN', 'AUX', 'NUL', 'COM1', 'COM2', 'COM3', 'COM4',
                  'COM5', 'COM6', 'COM7', 'COM8', 'COM9', 'LPT1', 'LPT2',
                  'LPT3', 'LPT4', 'LPT5', 'LPT6', 'LPT7', 'LPT8', 'LPT9'}
SAVE_DIR = Path(__file__).resolve().parent / "SavedTasks"


# functions
def initial_setup() -> bool:
    """Initializes ./SavedTasks directory if necessary."""
    print("Running Initial Setup...")
    try:
        SAVE_DIR.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        print(f"Setup Failed: {e}")
        return False
    print("Setup Complete...")
    return True


def input_file_name() -> str | None:
    while True:
        name = input(f"Enter file name ('{EXIT_INPUT}' to exit): ")
        if name == EXIT_INPUT:
            print("Exiting...")
            return None

        if not name:
            print("File name cannot be empty.\n")
            continue

        if set(name) & set(RESERVED_CHARS):
            print(f"File name cannot contains a reserved character.\n")
            continue

        if any(ord(char) < 32 for char in name):
            print("File name contains a character whose integer representation is in the range 1 through 31.\n")
            continue

        if name.split('.')[0].upper() in RESERVED_NAMES:
            print(f"File name uses a reserved name.\n")
            continue

        if name.endswith((" ", ".")):
            print("File name cannot end with a space or a period.\n")
            continue

        if len(name) > 255:
            print("File name cannot exceed 255 characters.\n")
            continue

        return name


def get_file_name() -> str | None:
    while True:
        print(
            "1. Input a file name",
            "2. Use timestamp",
        sep='\n')
        choice = input("Enter your choice: ")
        print()
        match choice:
            case "1":
                return input_file_name()
            case "2":
                return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            case _:
                print(invalid_input(max_n=2), "\n")


def save_as_json(tasks: TasksMenu) -> bool:
    if not tasks:
        print("No tasks.\nCould not save.")
        return False

    file_name = get_file_name()
    if file_name is None:
        return False

    print(f"Saving tasks...")
    file_path = SAVE_DIR / (file_name + ".json")
    if file_path.is_file():
        print(f"'{file_path}' already exists.")
        if not ask_user("Do you want to overwrite the existing file?"):
            print("Could not save.")
            return False

    with open(file_path, 'w') as file:
        task_list = [{"Task": task.name, "Marked": task.marked} for task in tasks]
        json.dump(task_list, file, indent=2)

    print(f"Saved tasks at {file_path}.")
    return True


def select_file_from_dir() -> Path | None:
    files = list(SAVE_DIR.glob("*.json"))
    print(SAVE_DIR, files)
    if not files:
        print("No .json files were found.")
        return None

    number_of_files = len(files)

    print(f"Files in {SAVE_DIR}:")
    for index, file in enumerate(files, start=1):
        print(f"{index} | {file.name}")

    while True:
        choice = input(f"\nEnter a file index ('{EXIT_INPUT}' to exit): ")
        if choice == EXIT_INPUT:
            print("Exiting...")
            return None

        try:
            return files[int(choice) - 1]
        except (ValueError, IndexError):
            print("\n" + invalid_input(max_n=number_of_files))


def load_from_json(tasks: TasksMenu) -> bool:
    file_path = select_file_from_dir()
    if file_path is None:
        return False

    print(f"Loading {file_path}...")
    tasks.reset()
    try:
        with open(file_path, 'r') as file:
            task_list = json.load(file)
    except PermissionError:
        print(f"Permission denied reading: {file_path}")
        return False
    except json.JSONDecodeError:
        print(f"File is not valid JSON: {file_path}")
        return False

    try:
        for task_dict in task_list:
            tasks.append(name=task_dict["Task"], marked=task_dict["Marked"])
    except (KeyError, TypeError) as e:
        print(f"Save file has an unexpected format: {e}")
        return False

    print("Tasks were loaded successfully.")
    return True


def export_image(tasks: TasksMenu) -> None:
    if not tasks:
        print("No tasks.\nCould not export image.")
        return

    file_name = get_file_name()
    if file_name is None:
        return

    print(f"Exporting Image...")
    file_path = SAVE_DIR / (file_name + ".png")
    if file_path.is_file():
        print(f"'{file_path}' already exists.")
        if not ask_user("Do you want to overwrite the existing file?"):
            print("Could not export.")
            return 

    im = tasks_image(tasks)
    if im is None:
        print("Could not export image.")
        return
    im.save(file_path)
    print(f"Exported image at {file_path}.")
    im.show()