import csv


class Task:
    def __init__(self, name, description, priority):
        self.name = name
        self.description = description
        self.priority = priority
        self.done = False

class ToDoList:
    def __init__(self):
        self.tasks = {}

    def add_task(self,name,description,priority):
        if not name in self.tasks :
            self.tasks[name] = Task(name, description, priority )
            return True
        else :
            return False 

    def show_tasks(self):
        if not self.tasks :
            print('No task')
        else :
            for name, task in self.tasks.items():
                done = "Done" if task.done else "Not Done"
                print(f'{name} | {task.description} | {task.priority} | {done}')
    def remove_task(self,name):
            return self.tasks.pop(name, None) is not None     
    def complete_task(self, name):
        if name in self.tasks:
            self.tasks[name].done = True
            return True
        else:
            return False
    def open_file(self, file_name):
        with open(file_name, 'r', encoding='utf-8', newline='') as csvfile :
            reader = csv.DictReader(csvfile)
            for raw in reader :
                name = raw.get('name')
                description = raw.get('description')
                priority = raw.get('priority')
                done = raw.get('done')
                self.tasks[name] = Task(name, description, priority)
                if done == 'True':
                    self.tasks[name].done = True
                else:
                    self.tasks[name].done = False
                

    def write_file(self, file_name) :
        fieldnames = ['name', 'description', 'priority', 'done']
        with open(file_name , 'w', encoding='utf-8', newline='') as csvfile :
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames )
            writer.writeheader()
            for task_name, task_object in self.tasks.items() :
                writer.writerow({
                    'name' : task_name,
                    'description' : task_object.description,
                    'priority' : task_object.priority,
                    'done' : task_object.done
                    })
        print(f'task successfully saved at {file_name}')

def menu():
    list_task = ToDoList()
    try :
        list_task.open_file('file.csv')
    except FileNotFoundError:
        print('file.csv not found')
    while True :
        print("\nمنوی لیست کارها")
        print("1. Add Task")
        print("2. Show all Tasks")
        print("3. Remove Task")
        print("4. complete Task")
        print("5. Exit ")
        
        choice = input("Select one: ")

        if choice == "1":
            name = input('Task name: ')
            description = input('Task description: ')
            priority = input('Priority: ')
            if list_task.add_task(name, description, priority):
                print(f'task {name} added ')
            else :
                print('The task name is duplicate.')

            list_task.write_file('file.csv')
    
        elif choice == "2":
            list_task.show_tasks()
        
        elif choice == "3":
            name = input('Task name to remove: ')
            if list_task.remove_task(name) :
                print('task removed')
            else :
                print(f'{name} not found')
            list_task.write_file('file.csv')

        elif choice == '4':
            name = input('Task name to complete: ')
            if list_task.complete_task(name):
                print(f'{name} marked as completed')
            else :
                print(f'{name} not found')
            list_task.write_file('file.csv')
        
        elif choice == "5":
            print("Exiting program...")
            break  
        else:
            print("Invalid choice. Try again.")

        
        

if __name__ == '__main__' :
    menu()





