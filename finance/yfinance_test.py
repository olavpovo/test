import yfinance as yf

symbols=[]
quan=[]
us_sum=0
ca_sum=0
mv=0
with open ("yahoo.csv","r") as doc:
    for item in doc:
        e=item.split(",")
        symbols.append(e[0])
        quan.append(e[11])

for symbol in range(1,len(symbols)-1):
    info=yf.Ticker(symbols[symbol])
    print(symbols[symbol])
    print(quan[symbol])
    fast=info.fast_info
    try:
        if quan[symbol]== "":
            quan[symbol]=0
        elif symbols[symbol] == "DNN260116C00003000":
            pass
        else:
            mv=float(quan[symbol])*float(fast.day_high)

        print(f"Market Value: {mv:2f}")
        if symbols[symbol].endswith('.TO'):

            ca_sum+=mv
        elif quan[symbol] != 0:
            us_sum+=mv
    except (ValueError):
        print("VE")
        continue
print(f"Total: US: ${us_sum:.2f}, Canada: ${ca_sum:.2f}")

print(f"${((us_sum*1.3)+(ca_sum)):.2f}")



