import json
import os

if os.path.exists("expenses.json"):
    with open("expenses.json", "r") as f:
        expences = json.load(f)
else:
    expences = []

print("-----Expenses Tracker Python Mini Project-----")



while True:
    print("\n1. Add expences 2. view expences 3. exit")
    try:
        option = int(input("Choose (1-3): "))
    except ValueError:
        print("Please enter a valid number (1-3)!")
        continue

    if option==1:
        category = input("Category (e.g. Food, Travel): ")
        item = str(input("item Name: "))
        try:
            cost = int(input("Cost Of Item: "))
        except ValueError:
            print("Please enter a valid number for cost!")
            continue
       
        expences.append({"item": item, "cost": cost,"category": category})

        with open("expenses.json", "w") as f:
            json.dump(expences, f, indent=2)

    elif option==2:
        total = sum(e["cost"] for e in expences)
        # print("Total:", total, "Rupees")
        print("Your Expences are approx ",total,"💲")
        for i, e in enumerate(expences, 1):
         print(f"{i}. {e['item']} ({e.get('category', 'General')}) - {e['cost']}")


    elif option==3:
        print("Thank You !🙏 \n We Help Any Time 💲 \n Just Type  'python main.py' ")
        break

    else:
        print("Invalid Range")



