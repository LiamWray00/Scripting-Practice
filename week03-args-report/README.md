# Week 3: Log report with arguments

Takes an auth log as an argument, checks that the file exists, and saves a report of the failed SSH logins to a file instead of just printing them. Builds on the Week 2 parser.

## Usage

    ./report.sh auth.log
    python3 report.py auth.log

If the file doesn't exist, the Bash script prints an error and stops.

The Python version doesn't check the file or save the report yet. It prints to the terminal.

## What the report shows

- Total failed logins
- How many were for invalid (nonexistent) users
- The top 3 source IPs by number of failed attempts
- Failed logins for root, admin, and liam with time, user, and source IP

## What I learned in Bash

- Counting with `sort | uniq -c | sort -nr | head -n 3`, and why the order matters (`uniq` only counts repeats that are next to each other)
- Pulling the IP out with `grep -o` instead of relying on its position in the line, since "invalid user" lines have extra words
- Giving `grep` more than one file adds the filename to every line, which is how I found a bug that doubled my results

## What I learned in Python

- `dict.get(ip, 0) + 1` starts a count at 0 the first time an IP shows up, the same job `uniq -c` did in Bash
- `sorted(..., key=lambda item: item[1], reverse=True)[:3]` sorts the IPs by count, highest first, and keeps the top 3, like `sort -nr | head -n 3`
