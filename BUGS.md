\#	Function	Bug	Cause	Fix

1	round\_up\_kg	2.3 becomes 2	int()	math.ceil()

2	chargeable\_weight	Lower weight selected	min()	max()

3	parse\_amount	ValueError for commas	Comma not removed	Remove comma

4	discount\_percent	Incorrect threshold discount	> operator	>= operator

5	add\_line	Previous lines retained	Mutable default list	None default

6	invoice\_total	First amount skipped	Loop starts at 1	Start at 0

