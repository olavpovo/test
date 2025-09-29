##### THIS CLASS IS ONLY FOR APP LOGIC
##### class Task, will be task-specific activities, provide it with task attributes and methods of operation on a task from the tasklist dict.

##### edit_task,add_entry,task_stats

from datetime import timedelta,datetime

### attributes: name, id, group, frequency, interval, completions, added

class Task():

    def __init__(self,deets):
        if 'Name' in deets:
            self.name=deets['Name']
        else:
            self.name="No Name"
        if 'completions' in deets:
            date_list=[]
            if len(deets['completions'])==0:
                self.completions=date_list
            else:
                for item in deets['completions']:
                    item=datetime.strptime(item,'%d%m%Y')
                    date_list.append(item)
                    self.completions=date_list
        else:
            self.completions=[]
        self.group=deets['Group']
        self.freq=deets['Frequency']
        self.interval=self.set_interval()

        self.added=datetime.today()
        self.id=deets['id']

    def set_interval(self):
        intervals={'D':1,'W':7,'BW':14,"M":30,"Y":365,"I":1000}

        if self.freq in intervals:
            return timedelta(days=intervals[self.freq])
        else:
            return None



    def add_entry(self,entry):
        entry=entry.upper()
        if entry == "T":
            processed=datetime.today()
        else:
            processed=datetime.strptime(entry,'%d%m%Y')

        self.completions.append(processed)
        
    
    def edit_task(self,entry,name):
        if entry == "N":
            self.name=name
        elif entry == "F":
            self.freq=name
        elif entry == "G":
            self.group=name
        

    def task_stats():
        pass


        
        
        