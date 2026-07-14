import random
score = 0
play = input("Do you want to play Rock, Paper, Scissors? (yes/no): ").lower().strip()
while play == 'yes':
    computer = random.choice(['rock', 'paper', 'scissors'])
    user = input("Enter your choice (rock, paper, scissors): ").lower()

    if user == computer:

        print("It's a tie! Both chose", user)    
      

    elif ((user == 'rock' and computer == 'scissors') or
            (user == 'paper' and computer == 'rock')    or 
        (user == 'scissors' and computer == 'paper')):

        print("You win! You chose", user, "and the computer chose", computer)    
        score += 1


    elif ((user == 'rock' and computer == 'paper') or
            (user == 'paper' and computer == 'scissors') or
            (user == 'scissors' and computer == 'rock')):
        print("You lose! You chose", user, "and the computer chose", computer)  
        score -= 1
    

    play = input("Do you want to play again? (yes/no): ").lower()

print("Your score is:", score) 
