import subprocess

#subprocess.run('touch file.txt')
subprocess.run(['ls','-atl'])
subprocess.run('ls -at1',shell=True)
subprocess.run(['cd','..','mkdir','aaa.txt','ls'])