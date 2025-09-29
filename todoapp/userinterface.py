from tasklist import TaskList


class UserInterface:
    def __init__(self):
        self.app=TaskList()

    def menu(self):
        print("\nTodo's App\n")
        print("Choose Option from Below:")
        print("TASK MENU\n")

        print("1. Add a Task:")
        print("2. Edit a Task")
        print("3. Remove Task")
        print("4. List Tasks\n")
        print("ENTRY MENU\n")

        print("5. Add Entry:")
        print("6. Edit Entry:")
        print("7. Run Function")
        print("8. Load New File")
        print("0 to EXIT\n")
    
    def start(self):
        print()
        self.menu()

        while True:

            entry= input("Entry:")

            if entry == "0":
                self.app.close()
                break
            elif entry == "1":
                print("\n-- Add a task --\n")

                details={}
                details['Name']= input("Name of Task: ")
                details['Group']=input(f"Group for '{details['Name']}'': ")
                details['Frequency']=input("Frequency: ") 
                
                
                self.app.add_task(details)
                print()
                
            elif entry == "2":
                self.edit_task()
            elif entry == "3":
                self.remove_task()

            elif entry == "4":
                self.app.list_all()
            elif entry == "5":
                self.add_entry()
            elif entry == "6":
                self.edit_entry()
            elif entry == "7":
                pass
            elif entry == "8":
                file_input=input("(M)ain or any for (T)esting file: ")
                self.app.load_file(file_input)

    def remove_task(self):
        print("\n-- Remove a task --\n")

        for task in self.app.tasklist.values():
            print(f"{task.id}: {task.name}")
        choice=int(input(f"\nPick a number (< {len(self.app.tasklist)}): "))
        self.app.remove_task(choice)        
        print()

    def add_entry(self):
        print("\n-- Add an Entry --\n")

        for task in self.app.tasklist.values():
            print(f"{task.id}: {task.name}")
        choice=int(input(f"\nPick a number (< {len(self.app.tasklist)}): "))
        entry=input("(T)oday or Different Date,[DDMMYY]: ")
        self.app.tasklist[choice].add_entry(entry)        
        print()

    def edit_task(self):
        print("\n-- Edit a Task --\n")

        for task in self.app.tasklist.values():
            print(f"{task.id}: {task.name}")
        choice=int(input(f"\nPick a number (< {len(self.app.tasklist)}): "))
        print()

        for i,v in self.app.tasklist[choice].__dict__.items():
            if i == 'completions' or i == 'added' or i == 'id' or i == 'interval':
                continue
            print(f"{i.capitalize()}: {v}")
        entry= input("Pick (N)ame, (G)roup or (F)requency: ").upper()
        if entry == "N":
            name=input(f"Enter new name for '{self.app.tasklist[choice].name}': ")
            self.app.tasklist[choice].edit_task(entry,name)
        elif entry == "G":
            name=input(f"Enter new group for '{self.app.tasklist[choice].name}': ")
            self.app.tasklist[choice].edit_task(entry,name)
        elif entry == "F":
            name=input(f"Enter new frequency for '{self.app.tasklist[choice].name}': ")
            self.app.tasklist[choice].edit_task(entry,name)

