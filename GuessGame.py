pas = 'saga123'
while True:
    user_input = input("Enter your guess: (enter 'exit' to quit)")
    if user_input == pas:
        print("You guessed it right")
        break
    elif user_input =='exit':
        print("Exiting the game")
        break
    else:
        print("Try again")
    
