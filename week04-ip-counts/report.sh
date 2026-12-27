#!/usr/bin/env bash

printf "Total failed logins: "

	grep -i "failed password" auth.log | wc -l  

echo "--------------------------------------------------------"

printf "Invalid user attemtps: "

	grep -i "invalid user" auth.log | wc -l

echo "--------------------------------------------------------"

echo "Top source IPs: "

	grep -i "failed password" auth.log | grep -o "from [0-9.]*" | sort | uniq -c | sort -nr | head -n 3

echo "--------------------------------------------------------"

printf "Failed logins for root, admin, and user liam: \n\n "


#need to add if else because 2 variations of line
#add date and time

grep -i "failed password" "$1" | grep -wE "root|admin|liam" | awk '{ 
	if ($9 == "invalid")
		print $1, $2, $3, "by", $11, "from", $13;

	else 
		print $1, $2, $3, "by", $9, "from", $11;
}'

 
