name = input("What is your name? ")
goal = input("What is your daily goal? ")

with open("journal.txt", "a") as file:
    file.write(f"Name: {name}, Goal: {goal}\n")

print("Entry saved to journal.txt")
