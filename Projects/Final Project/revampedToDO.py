filepath = "Projects/Final Project/list.txt"
answer = input('would you like to add a task to your to do list, remove a task from your todo list, sort the list, list out the to do list, or end the program(add, remove, sort, list, end): ').strip().lower()
while answer != 'end':

    if answer == 'add':
        ask = input('what task would you like to add to the list: ').strip().lower()
        if ask:
            with open(filepath, 'a') as file:
                file.write(ask + '\n')
    elif answer == 'remove':
        ask = input('what task would you like to remove to the list: ').strip().lower() #https://pynative.com/python-delete-lines-from-file/ used to find how to delete specific line
        with open(filepath, 'r') as file:
            lines = file.readlines()
        with open(filepath, 'w') as file:
            for line in lines:
                if line.strip() != ask:
                    file.write(line)
    elif answer == 'sort':
        with open(filepath, 'r') as file:
            lines = [line.strip() for line in file if line.strip()]
        lines.sort()
        with open(filepath, 'w') as file:
            for line in lines:
                file.write(line + '\n')
        print('list sorted')
    elif answer == 'list':
        with open(filepath, 'r') as file:
            for line in file:
                if line.strip():
                    print(line.strip())
    else:
        print('invalid input')

    answer = input('would you like to add a task to your to do list, remove a task from your todo list, sort the list, list out the to do list, or end the program(add, remove, sort, list, end): ').strip().lower()