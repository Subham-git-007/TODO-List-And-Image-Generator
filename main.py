# imports
import sys
from classes import Menu, TasksMenu
from file_io import (
    initial_setup, 
    save_as_json, 
    load_from_json, 
    export_image
    )
from actions import (
    invalid_input,
    confirm_unsaved,
    view_tasks,
    add_task,
    toggle_task,
    remove_task,
    sort_tasks
    )


# functions
def main():
    main_menu = Menu(title="TODO")
    options = [
        "View Task List",   # 1
        "Add New Task",     # 2
        "Remove A Task",    # 3
        "Mark/Unmark Task", # 4
        "Rearrange Tasks",  # 5
        "Save Tasks as .json",      # 6
        "Load Tasks from .json",    # 7
        "Export Tasks as .png",   # 8
        "Stop Program"      # 9
    ]
    for option in options:
        main_menu.append(option)
    tasks = TasksMenu()
    unsaved_changes = False
    changing_actions = {
        "2": add_task,
        "3": remove_task,
        "4": toggle_task,
        "5": sort_tasks
    }

    while True:
        print(f"\n{main_menu}\n")
        choice = input("Enter your choice: ")
        print()
        match choice:
            case "1":
                view_tasks(tasks)
            case _ if choice in changing_actions:
                if changing_actions[choice](tasks):
                    unsaved_changes = True
            case "6":
                if save_as_json(tasks):
                    unsaved_changes = False
            case "7":
                if confirm_unsaved(unsaved_changes, description="load another file") and load_from_json(tasks):
                    unsaved_changes = False
            case "8":
                export_image(tasks)
            case "9":
                if confirm_unsaved(unsaved_changes, description="stop"):
                    print("Stopping...")
                    break
            case _:
                print(invalid_input(max_n=len(options)))

    print("Thank you for using 'TODO List And Image Generator'!")


if __name__ == "__main__":
    if not initial_setup():
        sys.exit(1)
    main()