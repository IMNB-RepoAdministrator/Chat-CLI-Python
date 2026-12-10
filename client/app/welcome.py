import subprocess
import sys

def welcome():
    if sys.platform == "linux" or sys.platform == "linux2":
        subprocess.run(["clear"])
    
    elif sys.platform == "win32":
        subprocess.run(["cls"])

    print("Welcome to Chat-CLI-Python.")
    print("Here")
    print("Please be civil and do not harass any player.")