from serpapi import GoogleSearch
from datetime import datetime,timedelta

class Flight:
    def __init__(self,info:str):
        strings=info.split(",")
        for i in range(len(strings)):
            if i == 0:
                airports=strings[i].split("-")
                self.destination=airports[1]
                self.origin=airports[0]

            elif i == 1:
                date=strings[i].split("-")
                self.departDate=datetime.strptime(date[0],'%d%m%y')
                try:
                    self.returnDate=datetime.strptime(date[1],'%d%m%y')
                except IndexError:
                    self.type="2"
                if len(date) == 1:
                    self.type="2"
                elif len(date) == 2:
                    self.type = "1"
                elif len(date) > 2:
                    self.type == "3"
            elif i == 2:
                self.bags=strings[i]
        self.params = {
            "engine": "google_flights",
            "departure_id": self.origin,
            "arrival_id": self.destination,
            "type":self.type,
            "outbound_date": datetime.strftime(self.departDate,'%Y-%m-%d'),
            "currency": "CAD",
            "hl": "en",
            "api_key": "3d04359109074907ef88e7fa280690ea23e42a440fb1c68859a9fe8b430f4942",
            "deep_search":"true",
            "show_hidden": "true"
            }
        if self.type == "1":
            self.params['return_date']=datetime.strftime(self.returnDate,'%Y-%m-%d')
        if self.bags == "1":
            self.params['bags']=self.bags
        self.flights=[]

    def get_flights(self):
        results= GoogleSearch(self.params).get_dict()
        for item in results:
            if item =='best_flights':
                for flight in results['best_flights']:
                    self.flights.append(FlightDetails(flight))
            elif item =='other_flights':
                for flight in results['other_flights']:
                    self.flights.append(FlightDetails(flight))

        
    
    def sort_price(self):
        self.get_flights()
        newList=sorted(self.flights,key=lambda x: x.price)
        pass



    




        
class FlightDetails:
    def __init__(self,flightinfo:dict):
        self.price=flightinfo['price']  
        self.duration=timedelta(minutes=flightinfo['total_duration'])
        self.layover_duration=0
        for item in flightinfo:
            if item == 'layovers':
                self.layovers=len(flightinfo['layovers'])
                for layover in flightinfo["layovers"]:
                    self.layover_duration+=layover['duration']
                self.layover_duration=timedelta(minutes=self.layover_duration)
            elif item == 'flights':
                self.legs=[]
                for leg in flightinfo[item]:
                    self.legs.append(leg)
            if len(self.legs) > 1:
                self.layovers=len(self.legs)-1
            else:
                self.layovers=0

    def sort_price(self):
        pass



        



            


