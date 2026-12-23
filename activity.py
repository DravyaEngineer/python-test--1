print("Number Guessing Game")

secret=38
max_attempts=5
attempts_used=0
won= False

print(" Welcome to the Number Guessing Game! ")
print("Guess a number between 1 to 50. You have 5 attempts to guess teh right answer.")

while attempts_used < max_attempts and not won:
    guess=int(input("Guess your number and if wrong a hint will reveal one secret at a time: "))
    if guess <= 10:
        hint="The secret number is greater than 10"
        print("Your guess is wrong, ",hint)
        attempts_used= attempts_used +1
    elif guess <=20:
        hint="the secret number is greater than 20"
        print("Your guess is wrong", hint)   
        attempts_used= attempts_used +1
    elif guess <=30:
        hint= "The secret number is greater than 30"
        print("Your guess is wrong", hint)  
        attempts_used =attempts_used +1
    elif guess <=40:
        hint="You are on the right path"   
        print("You are very close to the secret number")
        attempts_used=attempts_used+1 
    
    elif guess >=40 :
        hint="The secret number is smaller than 40" 
        print("You guess is wrong ",hint)
        attempts_used = attempts_used +1
    else:
        print("YOur guesses has been wrong and you have lost")   
    if guess == 38:
        won = True
        print("You have guessed the right number!,")
        print(won)