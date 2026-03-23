# Disk Usage

# Print total, used, and free disk space on your machine.
import sys
import shutil
path=sys.argv[0]
print(shutil.disk_usage(path))
a,b,c=shutil.disk_usage("/")
print("Total size gb : ",a//(1024**3))
