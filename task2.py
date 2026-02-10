import csv

with open("students.csv", newline="") as csvfile:
    reader = csv.DictReader(csvfile)  
    
    print("Students who passed:")
    for row in reader:
        if row["Status"] == "Pass":  
            print(row["Name"])