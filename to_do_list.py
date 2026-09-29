tasks = []
while True:
    print("\n========================")
    print("TO-DO-LIST".center(23))
    print("========================")
    print("1. Add task")
    print("2. View tasks")
    print("3. Update tasks")
    print("4. Delete task")
    print("5. Exit")
    print("========================")
    choice = int(input("Choose your option: "))
    match choice:
        case 1:
            task = input("Enter your task: ")
            tasks.append(task)
        case 2:
            for i in range(len(tasks)):
                print(i + 1, tasks[i])
        case 3:
            number = int(input("Enter task number: "))
            index_num = number - 1
            new_task = input("Enter new task: ")
            tasks[index_num] = new_task
            print("Updated task", tasks[index_num])
            print("Task updated successfully")
        case 4:
            number = int(input("Enter task number: "))
            index_num = number - 1
            tasks.pop(index_num)
            print("Task successfully deleted")
        case 5:
            print("Thank you for using the TO-DO-LIST")
            break
        case _:
            print("Invalid Input!\nTry Again!")