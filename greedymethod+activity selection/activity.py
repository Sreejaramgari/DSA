#Activity Selection using greedy
n = int(input("Enter number of activities: "))
activities = []
for i in range(n):
    start= int(input(f"Enter start time activity {i+1}: "))
    end= int(input(f"Enter end time activity {i+1}: "))
    activities.append((start, end))
activities.sort(key= lambda x:x[1])
selected = [activities[0]]
last_end= activities[0][1]
for i in range(1, n):
     if activities[i][0] >= last_end:
         selected.append(activities[i])
print("\n Selected activities: ")
for start, end in selected:
    print(f"{start}, {end}")
print("no of activities:", len(selected))

#coin exchange program
coins = [2000, 500, 200, 100, 50, 20, 10, 5, 2, 1]
amount= int(input("Enter amount: "))
print("\nCoins used: ")
count = 0
for coin in coins:
    if amount>=coin:
        num= amount//coin
        count+= 1
        amount %= coin
        print(f"{coin}X {num}")
print("\n Total coins/notes used", count)



