import random
# List of words to choose from
words = ['apple', 'banana', 'mango', 'grape', 'peach', 'cherry', 'lemon']
word = random.choice(words)
guessed_letters = []
attempts = len(word) + 2

print("🎮 Welcome to Hangman!")
print(f"Hint: It's a fruit 🍓")
print("_ " * len(word))

while attempts > 0:
    guess = input("\nEnter a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("⚠️ Please enter a single alphabetic character.")
        continue

    if guess in guessed_letters:
        print("🔁 You've already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Good guess!")
    else:
        print("❌ Wrong guess!")
        attempts -= 1

    display_word = ''.join([char if char in guessed_letters else '_' for char in word])
    print(' '.join(display_word))

    if '_' not in display_word:
        print("\n🎉 Congratulations! You guessed the word correctly.")
        break
else:
    print(f"\n💀 Game Over! The word was '{word}'. Better luck next time!")
