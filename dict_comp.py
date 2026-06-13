# import random
#
# # Produce a random score for all names in a list, and make it into a dictionary.
# names = ["Alex", "Beth", "Caroline","Dave", "Elanor", "Freddie"]
#
# student_scores = {student:random.randint(1,100) for student in names}
# print(student_scores)
#
# # only take students if they pass and put them in the list
# passed_students = {student: score for (student, score) in student_scores.items() if score >= 60}
# print(passed_students)

# PANDAS DATA FRAMES LIST COMP
import pandas as pd

student_dict = {
    "student": ["Elijah", "Angela", "James", "Lily"],
    "score": [56, 76, 98, 87]
}
# Traditional way to loop dicts
# for (key, value) in student_dict.items():
#     print(value)

student_df = pd.DataFrame(student_dict) # make dict a df

# Traditional looping for the df
# for (key, value) in student_df.items():
#     print(key, value)

# Pandas built in method to iterate(The list comp version
for (index, row) in student_df.iterrows(): # iterate
    if row.student == "Elijah": # conditional
        print(row.score) # specific expression
