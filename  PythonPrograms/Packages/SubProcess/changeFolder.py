import subprocess
import os


os.chdir("..")
os.chdir("..")
result=subprocess.run(["ls"])
print(result)