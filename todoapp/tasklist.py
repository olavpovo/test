##### THIS CLASS IS ONLY FOR APP LOGIC
##### class TaskList, will be taskList-specific activities, provide it with task attributes and methods of operation on a task from the tasklist dict.

##### add_task,remove task,run_function,load_file, close(), list_all

from fileloader import FileLoader
from task import Task
from datetime import datetime

class TaskList:
    def __init__(self):
        self.tasklist={}
        self.id=0

### ADD A TASK TO TASKLIST
    def add_task(self,dts):
        self.id+=1
        dts['id']=self.id
        self.tasklist[self.id]=Task(dts)

### REMOVE A TASK FROM TASKLIST
    def remove_task(self,input):
        print(f"Removing {input}: {str(self.tasklist[input].name)}")

        del self.tasklist[input]
                

### RECURSIVELY RUN TASKLIST TO FIND ITEMS DUE:
    def run_function(self):
        filename="main_todo.json"

### LOAD A set of TASKs TO TASKLIST
    def load_file(self,input):
        self.filename="main_todo.json"
        if input != "M":
            self.filename="todo.json"
        self.fileloader=FileLoader()
    
        tasklist_temp=self.fileloader.load_file(self.filename)
        for details in tasklist_temp.values():
            self.id+=1
            details['id']=self.id
            self.tasklist[self.id]=Task(details)
        return self.tasklist
    
### LOAD A set of TASKs TO TASKLIST

    def close(self):
        ct={}
        for item,values in self.tasklist.items():
            info={}
            info['Name']=values.name
            info['Added On']=datetime.strftime(values.added,'%d%m%Y')
            info['Frequency']=values.freq
            info['interval']=values.interval.days
            info['Group']=values.group
            comps=[]
            for i in values.completions:
                comps.append(datetime.strftime(i,'%d%m%Y'))
            info['completions']=comps
            ct[item]=info
        print('Closed')
        self.fileloader.close(ct)


    def list_all(self):
        if len(self.tasklist) > 0:
            print("\nCurrent tasks in tasklist:\n")
            for task in self.tasklist.values():
                print(f"{task.id}: {task.name}")
                if len(task.completions)==0:
                    comps=0
                else:
                    comps=len(task.completions)
                    print(f"{comps} entries. Last Entry={datetime.strftime(task.completions[-1], '%d.%m')}")
                print()
        else:
            print("\nNo Tasks loaded. Add One or Load a File\n")
          

