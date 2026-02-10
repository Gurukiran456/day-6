import csv

with open("D:\DAILY TASKS\day 6\Company_Data.csv", newline="") as file:
   csv_file=csv.reader(file)
   print(list(csv_file)[0])
   for line in csv_file:
      print(line)