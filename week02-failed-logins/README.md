# Week 2: Failed SSH login parser

Reads a Linux auth log and prints the username and source IP for every failed SSH login, a check you'd use to spot common brute-force attempts. Written in Bash first and then Python.

## Run it

```bash
bash failed_logins.sh auth.log
python3 failed_logins.py auth.log
```

Both print a username and IP for each of the 64 failed logins in the sample `auth.log`, which is generated test data using documentation-range IPs.

## What I learned creating bash script

- Failed logins come in two formats. When the account doesn't exist, the log adds `invalid user`, shifting the username and IP two words right, so I used `if`/`else` in `awk` to check word 9.
- `grep` filters the log down first, then `awk` pulls fields by position (`$9`, `$11`).
- A missing quote in `awk` broke the whole line, so quoting is the first thing I check now.

## What I learned creating python script

- `line.split()` makes a list of words, and Python counts from 0, so awk's `$9` is `words[8]`.
- `sys.argv[1]` is Python's version of `$1`.
