def check_guess(guess, answer):
    global score
    still_guessing = True
    attempt = 0
    while still_guessing and attempt < 3 :
        if guess.lower() == answer.lower():
            print('correct Answer')
            score = score+1
            still_guessing = False
        else:
            if attempt < 2:
                    guess = input('Sorry wrong answer. please try again ')
            attempt = attempt +1
            
    if attempt == 3:
        print('The correct answer id '+ answer)
score = 0
print('Guess the Animal')
guess_1 = input('Which kind of Bear lives at the North Pole? ')
check_guess =(guess_1, 'polar bear')
guess_2 = input('Which is the fastest animal in the Earth? ')
check_guess = (guess_2, 'Cheetah')
guess_3 = input('which is the largest Animal? ')
check_guess = (guess_3, 'blue whale')  

print('Your Score is '+str(score))
           