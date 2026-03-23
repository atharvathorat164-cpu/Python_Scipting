import os
os.chdir("/Users/athorat/Desktop/File_Interaction_Python")
f=input("Enter File Name : ")
try:
    f1=open(f,"r")
except:
    print("Folder Notfound ")
else:
    print("Folder found at location")