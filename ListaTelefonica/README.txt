############
This program was made with the sole purpose of studying Python code
Python dictionaries, try-except, exception handling, file manipulation, strings, loop structures, command-based menu, text search algorythms, etc

#############
HOW DOES THIS PROGRAM WORK?

This program should manage a phone list for you
By default, it starts an empty list

The menu will offer you a series of commands you may type in, some need extra arguments with them
you can add a new (and modify an existing) contact by typing "add (name) (number)"
you can list all loaded contacts by typing "list (number of contacts per page)" and it will create a list with x contacts per page
you can search contacts by name by typing "search (term)" and it will return all contacts that include the string you typed
you can import contacts from a .txt file using "import (name_of_the_file.txt)", as long as the file is written in a line-by-libe format with "name:number"
you can export laoded contacts into a .txt file by using "export (name_of_the_file.txt)" and it will create a new text file or overwrite one if it already exists

the program is pretty clean and does okay with contact lists that aren't billion-entries-long
works with a lot of try-except blocks so most exceptions are handled without crashing the program