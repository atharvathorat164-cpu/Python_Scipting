import subprocess

result = subprocess.run("ls -at | echo 'hello'", shell=True, capture_output=True, text=True)
print(result.stdout)