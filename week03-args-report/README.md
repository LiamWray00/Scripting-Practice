# Week 3: Log report with arguments

Takes an auth log as an argument, checks that the file exists, and saves a report of the failed SSH logins to a file instead of just printing them. Builds on the Week 2 parser.

## Usage

    ./report.sh auth.log
    python3 report.py auth.log

Both save the report to `report.txt`. If no file is given or the file doesn't exist, they print an error and stop.

## What the report shows

- Failed logins for root, admin, and liam with time, user, and source IP

## What I learned

- Bash: `$1` is the first argument, `$#` is how many were given, and `[ ! -f "$file" ]` checks that a file is missing
- Bash: `{ ... } > report.txt` sends everything inside the braces to a file
- Bash: giving `grep` more than one file adds the filename to every line, which is how I found a bug that doubled my results
- Python: `sys.argv[1]` is the first argument, `os.path.exists()` checks the file, and `sys.exit(1)` stops the script
- Python: `print(..., file=out)` writes to a file instead of the terminal
