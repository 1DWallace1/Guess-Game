from random import randint 

num = randint(1, 9)
counter = 0

while True:
    guess = input('Guess my number: ')
    
    if guess == 'exit':
        print(f'You made {counter} guesses!')
        break
    
    guess = int(guess)
    counter += 1

    if guess == num:
        print('You guessed right!\n')
        print(f'It only took you {counter} guesses!')
        break
    elif guess < num:
        print('Too low!')
    else:
        print('Too high!')