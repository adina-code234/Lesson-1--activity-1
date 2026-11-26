
print("====ATM CASH DESPENSER====\n")
total_100 = total_50 = total_20 = total_10 = total_5 = total_1 = 0
customers_served = 0
total_dispensed = 0
serving = True
while serving:
    name = input("Enter customer name")
    amount = int(input("Enter withdrawl amount"))
    if amount <= 0:
        print("Invalid amount, please enter a valid number\n")
        continue 
    print(f"Dispensing {amount} units for {name}")
    remaining = amount 
    idx = 1
    while idx <= 6:
        if idx == 1:
            value = 100
        elif idx == 2:
            value = 50
        elif idx == 3:
            value = 20
        elif idx == 4:
            value = 10
        elif idx == 5:
            value = 5
        else:
            value = 1
            count = remaining // value
            if count > 0:
                print(count*value)
                if value == 100:
                     total_100 += count
                elif value == 50:
                     total_50 += count
                elif value == 20:
                     total_20 += count
                elif value == 10:
                     total_10 += count
                else:
                     total_1 += count
            idx += 1
    customers_served += 1
    total_dispensed += amount
    print("Transaction complete {name}")
    again = input("next customer(Yes/ No)")
    if again != "Yes":
        serving = "False"
print("\n ====Daily denomination report====")
for slot in range (1, 7):
    if slot == 1:
        value, total = 100, total_100
    elif slot == 2:
        value, total = 50, total_50
    elif slot == 2:
        value, total = 50, total_50
    elif slot == 2:
        value, total = 50, total_50
    elif slot == 2:
        value, total = 50, total_50
    else:
        value, total = 1, total_1
    if total > 0:
        print(" {value} unit notes despensed {total}")

            
        