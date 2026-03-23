import os
#os.system('export name="Atharva"')
print(os.environ[ "PATH"])
os.environ["Name"]="Atharva"
print(os.getenv("Name"))
print(os.system("echo $Name"))