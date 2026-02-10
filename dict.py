'''file=open("friends.txt","w")
print(file.write("\n guru:{marks:60}\n ananth:{marks:80}\n mallik:{marks:90}"))
file.close()
'''



'''
name = input("Enter student name: ")
marks = input("Enter marks: ")
with open("marks.txt", "a") as f:
    f.write("Ravi: -85")

with open("marks.txt", "r") as f:
    lines = f.readlines()
    print("Total students:", len(lines))'''


filename="example.txt"
with open(filename,"r") as file:
    line=file.readlines()
    print(f" total line length :{len(line)}")