import os
path=os.environ["PATH"]
print(f"{path}")
if path.startswith("/"):
    print("Danger")