import tkinter as tk
import random

guessnum = 0
MAX_GUESSES = 6


def getWord():
    global guessnum
    guessedWord = EntryBox.get().strip().lower()

    if guessedWord in wordlist:
        colors = ['grey'] * 5
        remaining_letters = list(chosenWord)

        # Pass 1: Find exact matches (Green)
        for kk in range(5):
            if guessedWord[kk] == chosenWord[kk]:
                colors[kk] = 'green'
                remaining_letters[kk] = None

        # Pass 2: Find misplaced letters (Gold)
        for kk in range(5):
            if colors[kk] == 'grey' and guessedWord[kk] in remaining_letters:
                colors[kk] = 'gold'
                remaining_letters.remove(guessedWord[kk])

        # Render the row of letter tiles
        for kk in range(5):
            label = tk.Label(
                text=guessedWord[kk].upper(),
                pady=8,
                font=("Arial", 16, "bold"),
                borderwidth=1,
                relief='solid',
                bg=colors[kk],
                fg='white'
            )
            label.grid(row=guessnum, column=kk, padx=3, pady=3, sticky=tk.NSEW)

        EntryBox.delete(0, tk.END)
        guessnum += 1

        # Check Win / Loss conditions
        if guessedWord == chosenWord:
            status_label.config(text="You won!", fg="green")
            GuessButton.config(state="disabled")
        elif guessnum >= MAX_GUESSES:
            status_label.config(
                text=f"Game Over! Word was: {chosenWord.upper()}", fg="red")
            GuessButton.config(state="disabled")
        else:
            status_label.config(text="")
    else:
        status_label.config(text="Invalid word, try again.", fg="red")


with open('Five_letterwords_new.txt') as file:
    wordlist = [w.strip().lower()
                for w in file.read().splitlines() if len(w.strip()) == 5]

chosenWord = random.choice(wordlist)

print
window = tk.Tk()
window.title("Wordle")
window.geometry("350x420")
window.config(bg="white")

# Make all 5 columns equal width so everything centers cleanly
for col in range(5):
    window.columnconfigure(col, weight=1, minsize=55)

EntryBox = tk.Entry(
    font=("Arial", 16, "bold"),
    justify="center",
    bg="white",
    fg="black",
    insertbackground="black",
    highlightthickness=2,
    highlightbackground="#cccccc",
    highlightcolor="#4a90e2"
)
EntryBox.grid(row=98, column=0, columnspan=5, pady=15, padx=40, sticky="ew")
EntryBox.focus()
window.bind('<Return>', lambda event: getWord())

GuessButton = tk.Button(
    text="Guess",
    command=getWord,
    font=("Arial", 12, "bold"),
    padx=20,
    pady=5
)
GuessButton.grid(row=99, column=0, columnspan=5, pady=5)

status_label = tk.Label(text="", font=(
    "Arial", 11, "bold"), bg="white", fg="black")
status_label.grid(row=100, column=0, columnspan=5, pady=10)

tk.mainloop()
