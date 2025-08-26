import random
class FruitQuiz:
    def __init__(self, fruit_colors):
        self.fruit_colors = fruit_colors
    def run_quiz(self):
        score = 0
        num_questions = 10
        for _ in range(num_questions):
            fruit, color = random.choice(list(self.fruit_colors.items()))
            user_answer = input(f"What color is {fruit}? ").lower()
            if user_answer == color.lower():
                print("Correct!")
                score += 1
            else:
                print(f"Incorrect. The color of {fruit} is {color}.")
        print(f"\nQuiz finished! Your score: {score}/{num_questions}")
fruit_data = {
    "apple": "red",
    "banana": "yellow",
    "blueberry": "blue",
    "orange": "orange",
    "grape": "green",
    "kiwi": "green",
    "strawberry": "red",
    "watermelon": "red",
    "lemon": "yellow",
    "cherry": "red",
    "pear": "green",
    "mango": "yellow",
    "plum": "purple",
    "peach": "pink",
    "pineapple": "yellow",
    "coconut": "brown",
    "papaya": "orange",
    "blackberry": "black",
    "raspberry": "red"
}
quiz = FruitQuiz(fruit_data)
quiz.run_quiz()

