# W4 2/4 Dictionary
# Tyrone Carter

# 1a - Create a dictionary with 10 elements

my_dict = {
    "name": "Tyrone",
    "city": "San Diego",
    "state": "California",
    "car": "BMW",
    "truck": "Chevrolet",
    "sport": "Boxing",
    "food": "Chicken",
    "school": "SDCCD",
    "course": "Python",
    "year": 2026
}

print(my_dict)

# 1b - Take user input and add it to dictionary

my_user_dict = {}

while True:
    ssn = input("Enter SSN: ")
    name = input("Enter Name: ")

    my_user_dict[ssn] = name

    choice = input("Do you want to continue (Y/N)? ")

    if choice.upper() == "N":
        break

print(my_user_dict)

# 1c - Check for valid key-value paris and duplicate keys

data = [
    ("Name", "Sarah Connor"),
    ("Date of birth", "1 Jan 1980"),
    ("Address", "1000 Black Mountain Drive", 92126),
    ("Name", "Jim Hawkins")
]

my_dict = {}

for item in data:
    if len(item) != 2:
        print("Invalid key-value pair:", item)
        print("Please enter only a key and a value.")
    else:
        key = item[0]
        value = item[1]

        if key in my_dict:
            print("Duplicate key found:", key)
            print("Please change the key.")
        else:
            my_dict[key] = value

print(my_dict)

# 1d - Convert list into dictionary using a loop

data_list = [
    ("Name", "Sarah Connor"),
    ("Date of birth", "1 Jan 1980"),
    ("Address", "1000 Black Mountain Drive")
]

new_dict = {}

for key, value in data_list:
    new_dict[key] = value

print(new_dict)

# 1e - Count words using a dictionary

text = """The tiger Panthera tigris is a large cat and a member of the genus Panthera native to Asia. It has a powerful, muscular body with a large head and paws, a long tail and orange fur with black, mostly vertical stipes. It is traditionally classified into nine recent subspecies, though some recognise only two subspecies, mainland Asian tigers and the island tigers of the Sunda Islands"""

words = text.lower().split()

word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

    print(word_count)

# 2a - Change d_copy and check d_orig

d_orig = {123: "Coconut"}
d_copy = d_orig

d_copy[123] = "Pineapple"

print(d_orig)
print(d_copy)

# 2b - Make a separate copy of the dictionary

d_orig = {123: "Coconut"}
d_copy = d_orig.copy()

d_copy[123] = "Pineapple"

print(d_orig)
print(d_copy)

# 2c - Generate an unhashable list error

my_dict = {}

my_list = [1,2,3]

my_dict[my_list] = "Test"

# Challenge 1 - Use a Tuple as a dictionary key

my_dict ={}

my_tuple = (1,2,3)

my_dict[my_tuple] = "This works"

print(my_dict)









