import random
words=["pen","pencil","bag","eraser","scale"]
ran=random.choice(words)
guessed=["_"]*len(ran)
wrong=0
print("You have only 6 gusses!")
while wrong<6 and "_" in guessed:
    print("\nWord:"," ".join(guessed))
    letter=input("Guess a letter:")

    if letter in ran:
        for i in range(len(ran)):
            if ran[i]==letter:
                guessed[i]=letter
        print("Correct Guess!")

    else:
        wrong+=1
        print("Wrong guess! Remaining:",6-wrong)


if "_" not in guessed:
    print("\n You Won! The word was:",ran)
else:
    print("\n Your lost! The word was:",ran)
