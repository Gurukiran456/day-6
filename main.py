''''file=open("example.txt","r") # read mode
print(file.readlines())

file.close()
'''
'''
file=open("example3.text","w") #write mode
'''
'''
file=open("example3.text","a") #append mode
file.write("\n qwertyuioplkjhgfdscve")
file.close()
'''
try:
    file=open("sample.txt","r")
    print(file.read())
    
except FileNotFoundError:
    print("file not found,plz open exisiting file")
finally:
    print("open existing file")

"""
with open(r"C:\Users\rgkir\OneDrive\Pictures\images.jpg","rb") as f:# read binary
print(f.read())
"""






