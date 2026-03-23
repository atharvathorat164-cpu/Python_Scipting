import os
os.chdir("/Users/athorat/Desktop")
os.mkdir("File_Interaction_Python")
os.chdir("/Users/athorat/Desktop/File_Interaction_Python")
#os.system("cd /Users/athorat/Desktop/File_Interaction_Python | touch file1.txt") it create sub process but in same directory
os.system('echo "Hi my Name is Atharva" > file2.py')