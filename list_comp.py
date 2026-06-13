# numbers =  [1,2,3]
# # new_numbers = [new_item for item in list]
#
# #tradtional
# new_list = []
# for n in numbers:
#     new_num = n + 1
#     new_list.append(new_num)
# print(new_list)
#
# # Comprehensive
# new_numbers = [n+1 for n in numbers]
#

# ------- Do nothing and add to a new list
# name = "Angela"
# letter = ""
# new_list = [letter for letter in name]
#
# print(new_list)

# Range

new_list = [n* 2 for n in range(1,7)]
print(new_list)


# Conditional list Comp

names = ["Alex", "Beth", "Caroline","Dave", "Elanor", "Freddie"]

# short_names = [name for name in names if len(name)]
# if the name you have, from the list of names is smaller than the length of 5, take that name you ahve assigned and add it to a new list

all_upper = [name.upper() for name in names if len(name) > 5]
print(all_upper)