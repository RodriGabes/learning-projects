###############
This program was made purely for practicing Python code
Python lists, strings, loop structures and ASCII table

##############
HOW THE PROGRAM WORKS?
Type in a string and it will grade it into a weak/medium/strong password as well as assign your string a score
The higher the score, the safer the password would be against bruteforcing

String must be at least 8 characters, all characters must be ASCII
At least one capital letter, at least one number, at least one special character
ASCII control characters or certain special characters forbidden for passwords are also invalid

The code will assign a base score depending on how long the string is and the letter/number/special character ratio:
Too many letters for too few numbers/special = lower base score
About as many letter as numbers/special = higher base score

After assigning the base score, the program check the string for obvious sequences and deducts score for each sequence found
Sequences like "ab", "12", "abcd", "1234", "54321" etc are deducted
Numerical sequences that resemble years like 2020, 1988, 2026, etc are heavily deducted as those are more easily guessed

Program is functional for most use cases and lightweight considering it doesn't check cracked hashes or common password lists like rockyou.txt
