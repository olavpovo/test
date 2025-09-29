##### Get all flights loaded into a list.
##### check if best flights available 

from serpapi import GoogleSearch
from datetime import datetime,timedelta

params = {
  "engine": "google_flights",
  "departure_id": "YYZ",
  "arrival_id": "IAH",
  "bags": "0",
  "type":"1",
  "outbound_date": "2025-12-17",
  "return_date": "2026-01-07",
  "currency": "CAD",
  "hl": "en",
  "api_key": "3d04359109074907ef88e7fa280690ea23e42a440fb1c68859a9fe8b430f4942",
  "deep_search":"true",
  "show_hidden": "true"

}

search = GoogleSearch(params)
results = search.get_dict()

best_fights=results['best_flights']
# insights=results['price_insights']
other_flights=results['other_flights']
prices=[]

flights=[best_fights,other_flights]

for deet in flights:
    for item in deet:
        if 'layovers' not in item:
            print("No Layovers")
            price=item['price']
            for flight in item['flights']:
                dep= flight['departure_airport']['name']
                ari= flight['arrival_airport']['name']
                airline=flight['airline']
                print(f"Departing: {dep}, \nArrival: {ari} \non {airline} at ${price}.\n")
            prices.append(price)
        else:
            count=len(item['layovers'])
            i=1
            print(f"Number of Layovers: {count}")
            for flight in item['flights']:
                duration=timedelta(seconds=int(flight['duration']))

                dep=flight['departure_airport']['name']
                ari=flight['arrival_airport']['name']
                print(f"Flight #{i}: \nFrom: {dep}\nTo:{ari} for {duration}")
                i+=1
            print(f"${item['price']}\n")
            prices.append(item['price'])


low=insights['typical_price_range'][0]
high=insights['typical_price_range'][1]
suggest=insights['price_level']

print(f"\nThe highest price is ${high} and the lowest price is ${low}, \nHigh or Well-Priced?: {suggest.capitalize()}")
print(f"\nToday's highest price is ${max(prices)} and the lowest price is ${min(prices)} \n")
    # for item in info:
# range=insights['price_history']

# newrange=[]
# lowest=10000
# highest=0
# for item in range:
#     date=datetime.fromtimestamp(item[0])

#     if item[1]<=lowest:
#         lowest=item[1]
#         lowest_date=date
#     elif item[1]>=highest:
#         highest=item[1]
#         highest_date=date
#     new_date=date,item[1]
#     newrange.append(new_date)

# print(f"\nLowest Price on {datetime.strftime(lowest_date, '%d/%m/%Y')}, Price: ${lowest}\nHighest Price on {datetime.strftime(highest_date, '%d/%m/%Y')}, Price: ${highest}")