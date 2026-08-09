import random

words = [
    "python",
    "computer",
    "programming",
    "developer",
    "keyboard",
    "algorithm",
    "database",
    "function",
    "variable",
    "software"
]

word = random.choice(words)

guessed_letters = set()
wrong_letters = set()

lives = 6

print("=" * 40)
print("🎯 WELCOME TO HANGMAN")
print("=" * 40)

while lives > 0:

    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("❤️ Lives:", lives)

    if wrong_letters:
        print("❌ Wrong guesses:", " ".join(wrong_letters))

    if all(letter in guessed_letters for letter in word):
        print("\n🎉 YOU WON!")
        print("The word was:", word)
        break

    guess = input("\nEnter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("❌ Enter only one letter.")
        continue

    if guess in guessed_letters or guess in wrong_letters:
        print("⚠️ You already guessed that letter.")
        continue

    if guess in word:
        guessed_letters.add(guess)
        print("✅ Correct!")

    else:
        wrong_letters.add(guess)
        lives -= 1
        print("❌ Wrong!")

else:
    print("\n💀 GAME OVER!")
    print("The word was:", word)

print("\nThanks for playing! 🎮")