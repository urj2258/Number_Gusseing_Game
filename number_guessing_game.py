import random

def displayOnScreen():
    print(r"""
             / _ \_   _  ___  ___ ___   /__   \ |__   ___    /\ \ \_   _ _ __ ___  | |__   ___ _ __ 
            / /_\/ | | |/ _ \/ __/ __|  / /\/ '_ \ / _ \  /  \/ / | | | '_ ' _ \ | '_ \ / _ \ '__|
           / /_\\| |_| |  __/\__ \__ \  / /  | | | |  __/ / /\  / | |_| | | | | | | |_) |  __/ |   
           \____/ \__,_|\___||___/___/  \/   |_| |_|\___| \_\ \/   \__,_|_| |_| |_|_.__/ \___|_|   
           """)

    print("🎉 Welcome to the Number Guessing Game! 🎉")
    print("🤔 I'm thinking of a number between 1 and 100.")
    difficultyType = input("⚡ Choose a difficulty. Type 'easy' or 'hard': ").lower()
    checkDifficulty(difficultyType)


def checkDifficulty(difficultyType):
    originalNum = random.randint(1, 100)

    while True:
        if difficultyType == 'easy':
            attempts = 10
            break
        elif difficultyType == 'hard':
            attempts = 5
            break
        else:
            print("❌ Invalid input. Try again.")
            difficultyType = input("⚡ Choose difficulty (easy/hard): ")
            continue

    for remaining in range(attempts, 0, -1):
        print(f"⏳ You have {remaining} attempts remaining to guess the number.")  
        userGuess = input("📝 Make a guess: ")
        if userGuess.isdigit():
            userGuess = int(userGuess)
            result = guessCalculation(userGuess, originalNum)
            if result:
                return
        else:
            print("⚠️ Invalid input! Please enter a number. You are wasting your attempts!")  

    print("💀 You've run out of guesses.")     


def guessCalculation(userGuess, originalNum):
    if userGuess < originalNum:
        print("📉 Too low")
        return False
    elif userGuess > originalNum:
        print("📈 Too high")
        return False
    else:
        print(f"🏆 You win! The correct guess was {originalNum}")
        return True


while True:
    displayOnScreen()
    while True:
        userWantToPlayAgain = input("🔄 Do you want to play again? Type 'y' for yes or 'n' for no: ").lower()
        if userWantToPlayAgain == 'y':
            break
        elif userWantToPlayAgain == 'n':
            print("🙏 THANK YOU FOR PLAYING OUR GAME")
            exit()
        else:
            print("❌ Invalid input")
