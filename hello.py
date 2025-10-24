print("Hello Print")
full_name = "Sadnam Saniat"

# lenght & indexing
print("Below are the outcome of len function & indexing:")
print(len(full_name))
print(full_name[7])
print(full_name[0:6])
print(full_name[0:])
print(full_name[:6])
print(full_name[:])

# escape_sequences (\n) (\") (\\) (\')
print("Below are the outcome of escape sequences:")
print("Sadnam \nSaniat")
print("Sadnam \'Saniat")
print("Sadnam \"Saniat")
print("Sadnam \\Saniat")

# formatted_strings
print("Below are the outcome of formatted strings:")
first = "Sadnam"
second = "Saniat"
full = f"{first} {second}"
print(full)

# string_methods
name = " sadnam saniat "

print("Below are the outcomes of string methods:")
print(name.upper())
print(name.lower())
print(name.title())
print(name.strip())
print(name.rstrip())
print(name.lstrip())
print(name.find("i"))
print(name.find("san"))
print(name.find("San"))
print(name.replace("s", "r"))
print("san" in name)
print("bad" in name)
