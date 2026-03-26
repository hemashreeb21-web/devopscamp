import datetime
import socket
import sys
import os
import getpass

def main():
    print("---- SYSTEM INFO ----")
    
    # Date & Time
    now = datetime.datetime.now()
    print(f"Date & Time: {now.strftime('%Y-%m-%d %H:%M')}")
    
    # Hostname
    hostname = socket.gethostname()
    print(f"Hostname: {hostname}")
    
    # Python Version
    print(f"Python Version: {sys.version.split()[0]}")
    
    # Current User
    current_user = getpass.getuser()
    print(f"Current User: {current_user}")
    
    # List and Count files in Directory
    files = [f for f in os.listdir('.') if os.path.isfile(f)]
    print("Files in Directory:")
    for f in files:
        print(f"- {f}")
    
    print(f"Total number of files: {len(files)}")
    
    # Accept user input
    try:
        user_input = input("Enter any text: ")
        print(f"You entered: {user_input}")
    except EOFError:
        pass

if __name__ == "__main__":
    main()
