# Week 3: Log report with arguments

Takes an auth log as an argument, checks that the file exists, and saves a report of the failed SSH logins to a file instead of just printing them. Builds on the Week 2 parser.

## Usage

    ./report.sh auth.log

If the file doesn't exist, the script prints an error and stops.

## What the report shows

- Total failed logins
- How many were for invalid (nonexistent) users
- The top 3 source IPs by number of failed attempts
- The list of failed logins with time, user, and source IP

## What I learned

- Counting with `sort | uniq -c | sort -nr | head -n 3`, and why the order matters (`uniq` only counts repeats that are next to each other)
- Pulling the IP out with `grep -o` instead of relying on its position in the line, since "invalid user" lines have extra words
- Giving `grep` more than one file adds the filename to every line, which is how I found a bug that doubled my results
