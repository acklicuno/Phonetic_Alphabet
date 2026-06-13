# {new_key:new_value for (index, row) in df.iterrows()}
# Create a dict in this format
# {"A": "Alfa", "B":"Bravo....}
# Create a list of the phonetic code words, from the user inputs
#ex. if you type Tom, it retuns a lisst with Thomas, Oscar and Mike
import pandas as pd

df = pd.read_csv("nato_phonetic_alphabet.csv")
new_dict = {row.letter: row.code for (index, row) in df.iterrows()}
print(new_dict)

# Take input from the user
# Take their string, and turn it into a list
# using list comp, do the double list iteration method, and say if in user list and dict list, put that into the list and return the code specfically in the list

def generate():
    user_input = input("Enter a word: ").upper()
    new = list(user_input)

    try:
       # final_list = [new_dict[letter] for letter in user_input if letter in new_dict] # new_dict[letter] is a dictionary look up expression here
       # For the exceptions, we drop the if statement from the list comp entirely so instead of asking "if this is in here, add it, if not pass over". To "Its in the dict, if its not, throw an error"
       final_list = [new_dict[letter] for letter in user_input]
    except KeyError:
        print("Invalid input. Only enter letters please.")
    else:
        print(final_list)

generate()