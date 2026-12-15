todos  = []

while True:
    user_input = input("Enter Add, Show, edit or Exit: ")
    user_input = user_input.strip()
    match user_input:
        case 'Add':
            todo = input("Enter a todo: ")

            todos.append(todo)

        case 'Show':
            #print(todos)
            for inputs in todos:
                print(inputs)

        case 'edit':
            number = int(input("which item you want to edit?"))
            number  = number  - 1
            new_todo = input("enter new item:")
            todos[number]=new_todo

        case 'Exit':
            break

print("chal nikal")

