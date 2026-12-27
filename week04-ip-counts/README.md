# Week 4: Failed logins by IP

Counts failed SSH logins, shows the top 5 source IPs, and flags any IP over a threshold. Builds on Week 3.

## Usage

    ./report.sh auth.log
    python3 report.py auth.log

## What the report shows

- Total failed logins
- How many were for invalid (nonexistent) users
- The top 5 source IPs, with any IP over 10 failed logins flagged

## What I learned in Bash

- Counting with `sort | uniq -c | sort -nr | head -n 5`, and why the order matters (`uniq` only counts repeats that are next to each other)
- Pulling the IP out with `grep -o` instead of relying on its position in the line, since "invalid user" lines have extra words

## What I learned in Python

- `dict.get(ip, 0) + 1` starts a count at 0 the first time an IP shows up, the same job `uniq -c` did in Bash
- `sorted(..., key=lambda item: item[1], reverse=True)[:5]` sorts the IPs by count, highest first, and keeps the top 5, like `sort -nr | head -n 5`
