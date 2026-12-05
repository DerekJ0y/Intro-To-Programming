filepath= "Projects/Final Project/list.txt"
answer = input('would you like to add a task to your to do list, remove a task from your todo list, list out the to do list, or end the program(add, remove, list, end): ').lower()
while answer!= 'end':

    if answer == 'add':
        ask = input('what task would you like to add to the list: ').lower()
        with open(filepath, 'a') as list:
            list.write('\n' + ask)
    elif answer == 'remove':
        ask = input('what task would you like to remove to the list: ').lower() #https://pynative.com/python-delete-lines-from-file/ used to find how to delete specific line
        with open(filepath, 'r') as list:
            lines = list.readlines()
        with open(filepath, 'w')as list:
            for line in lines:
                if line.strip('\n') !=ask:
                    list.write(line)
    elif answer == 'list':
        with open(filepath, 'r') as list:
            lines=[line.strip() for line in list if line.strip()]
        lines.sort()
        with open(filepath, 'w') as list:
            for line in lines:
                list.write(line + '\n')
        with open(filepath,'r')as list:
            for line in list:
                if line.strip():
                    print(line.strip())

    else:
        print('invalid input')

    answer = input('would you like to add a task to your to do list, remove a task from your todo list, list out the to do list, or end the program(add, remove, list, end): ').lower()