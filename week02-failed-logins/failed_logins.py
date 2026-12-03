import sys

# Get the log file name from the command line, like $1 in Bash
log_file = sys.argv[1]

print("Usernames and source IPs for failed logins")

with open(log_file) as f:
    for line in f:
      
        if "Failed password" in line:
            words = line.split()

            if words[8] == "invalid":
                user = words[10]
                ip = words[12]
              
            else:
                user = words[8]
                ip = words[10]

            print(user, ip)
