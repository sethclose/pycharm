import pandas as pd

alpha_df = pd.read_csv('nato_phonetic_alphabet.csv')
phonetic_dict = {row.letter: row.code for (index, row) in alpha_df.iterrows()}
print(phonetic_dict)

def generate_phonetic():
    word = input('Enter a word: ').upper()
    try:
        output_list = [phonetic_dict[letter] for letter in word]
    except KeyError:
        print(f'Not all letters in {word}.  Try again.')
        generate_phonetic()
    else:
        print(output_list)
generate_phonetic()

if False:
    # FileNotFoundError
    try:
        file = open('nope.txt')
        simple_dict = {'key': 'value'}
        value = simple_dict['key']
        #value = 'a' + 3
    except FileNotFoundError:
        print('File Not Found Error')
        file = open('nope.txt', 'w')
        file.write('Automatically created')
    except KeyError:
        print('Key Error')
        file = open('nope.txt', 'w')
    else:
        print('Exceptions Occurred')
    finally:
        print('Finally')
    #    raise ValueError("Holy Value Error")

    fruits = ["Apple", "Pear", "Orange"]

    # Catch the exception and make sure the code runs without crashing.
    print('\n\n')
    def make_pie(index):
        fruit = fruits[index]
        print(fruit + " pie")
    try:
        make_pie(4)
    except:
        print("Fruit Pie")