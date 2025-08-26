class Flashcard:
    def __init__(self, word, meaning):
        self.word = word
        self.meaning = meaning
    def __str__(self):
        return f"{self.word} : {self.meaning}"

flashcards = []
n = int(input("Enter number of flashcards you want to create: "))
for i in range(n):
    word = input("Enter word: ")
    meaning = input("Enter meaning: ")
    flashcards.append(Flashcard(word, meaning))

for card in flashcards:
    print(card)
        