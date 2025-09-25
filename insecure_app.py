import os

# hardcoded password (bad)
password = "admin123"

# dangerous eval usage
user_input = "2+2"
result = eval(user_input)

# insecure system call
os.system("ls -l")
