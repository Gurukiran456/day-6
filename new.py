'''try:
    file=open("sample.txt","r")
    print(file.read())
    
except FileNotFoundError:
    print("file not found,plz open exisiting file")
finally:
    print("open existing file")'''

try:
    file=open("sample.txt","r")
    print(file.read())
    file.close()
except Exception as e:
    print(" an occur expection:",e)