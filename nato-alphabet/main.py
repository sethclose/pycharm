import pandas as pd

alpha_df = pd.read_csv('nato_phonetic_alphabet.csv')
print({row.letter: row.code for index, row in alpha_df.iterrows()})

word = input('Enter a word: ')
print([row.code for letter in word for index, row in alpha_df.iterrows() if row.letter == letter.upper()])