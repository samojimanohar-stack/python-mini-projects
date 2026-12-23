expenses = []
while True:
    amount = int(input("Enter expense (or 0 to stop): "))
    if amount == 0:
        break
    expenses.append(amount)

print("Your expenses:", expenses)

total = 0
for item in expenses:
    total = total + item

print("Total spent:", total)

budget = int(input("What was your daily budget? "))
if total > budget:
    print("Warning! You went over budget.")
else:
    print("Great job! You stayed within budget.")

if len(expenses) > 0:
    print("Biggest expense:", max(expenses))
else:
    print("No expenses were entered.")
