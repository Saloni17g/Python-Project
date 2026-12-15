todos = []

while True:
    user_action = input("type add, show or exit:")
    user_action = user_action.strip()
    match user_action:
        case 'add' | 'Add':
            todo = input("enter a todo: ")
            todos.append(todo)
        case 'show' | 'Show':
            for items in todos:
                print(items)
        case 'exit'| 'Exit':
            break
        case _:
            print("please try again:")

print("thanks!")





