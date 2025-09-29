from FlightInfo import Flight

# oycy=Flight("YYZ-BOM,201025-201125,1").sort_price()
nancy=Flight("YYZ-IAH,171225-070126,0")
nancy.sort_price()
# pat=Flight("YYZ-CBR,310126,1").sort_price()
print(f"{nancy.origin} to {nancy.destination} with {nancy.bags} bags at the lowest price of ${nancy_sorted}")