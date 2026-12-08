exchange_rate = 4100

amount_usd = float(input("Enter amount in USD: "))
amount_riel = amount_usd * exchange_rate

print(f"Total amount: {amount_riel:,.2f} KHR")