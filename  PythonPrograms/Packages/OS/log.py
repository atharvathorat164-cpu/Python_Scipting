import os
os.system("clear")
os.system("pwd")
os.system("cd /var/log") #os.system("cd /var/") runs in a separate shell process, so the directory change does not affect the Python process.
os.chdir("/var/log")
os.system("ls")