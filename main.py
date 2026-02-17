#using the break keyword
letter = input("enter the letter: ")
word = input("enter the word: ")

for i in word:
    if i == letter:
        print("match found")
        break
    else:
        print("match not found")