import random
guess = random.randint(1,100)
print("Welcome to the guessing number game")

for i in range(1,11):
    num = int(input(f"Attempt {i}: "))

    if num < 1 or num > 100:
        print("Invalid Input. Enter a number between 1 and 100")
        continue
    
    if guess == num:
        print("You won!")
        break
    
    elif num > guess:
        print("Too High")
        
    else:
        print("Too Low")

else:
    print(f"You Lost! The Number was {guess}")

