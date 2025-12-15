def add_task_to_file(file_path):
    new_task = input("Enter new task: ")

    with open(file_path, "a", encoding="utf-8") as f:
        f.write(new_task + "\n")


add_task_to_file("data/todo.txt")
