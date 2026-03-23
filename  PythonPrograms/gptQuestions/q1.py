# #  System Info ,Write a script to print: Current user ,Current working
# #  directory ,OS type (Linux/Mac/Windows)



# import os

# os.system("echo $USER") #Print user
# os.system("pwd") # print pwd

# os.system("uname -a")



import platform

print(platform.system())
print(platform.platform())

