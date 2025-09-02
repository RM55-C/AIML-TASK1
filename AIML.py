import random
def display_instructions():
    print("\n===== Number Guessing Game =====")
    print("Instructions:")
    print("1. The computer will pick a number between 1 and 100.")
    print("2. Your task is to guess the number.")
    print("3. After each guess, you'll get a hint:")
    print("- 'Too High' if your guess is above the number.")
    print("- 'Too Low' if your guess is below the number.")
    print("4. The game ends when you guess correctly.")
    print("5. At the end, you’ll see how many attempts you made.\n")
def play_game():
    number_to_guess = random.randint(1, 100)
    attempts = 0
    while True:
        try:
            guess = int(input("Enter your guess (1–100): "))
            attempts += 1

            if guess < number_to_guess:
                print("Too Low! Try again.\n")
            elif guess > number_to_guess:
                print("Too High! Try again.\n")
            else:
                print("Correct! You guessed the number  and you won by",attempts,"attempts\n")
                break
        except ValueError:
            print("Invalid input. Please enter a number.\n")
def main():
    display_instructions()    
    while True:
        play_game()
        choice = input("Do you want to play again? (y/n): ").lower()
        if choice != 'y':
            print("Thanks for playing! Goodbye")
            break
main()
display_instructions()
play_game()

