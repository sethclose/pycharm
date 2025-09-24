from turtle import Turtle

ALIGNMENT = 'center'
FONT = ("Arial", 16, "bold")
COLOR = 'white'
X_LOCATION = 0
Y_LOCATION = 275
HIGH_SCORE_FILE = r'data/high_score.txt'


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.high_score = 0
        self.color(COLOR)
        self.penup()
        self.goto(X_LOCATION, Y_LOCATION)
        self.hideturtle()
        self.update_score()
        self.get_high_score()

    def get_high_score(self):
        with open(HIGH_SCORE_FILE, 'r') as file:
            self.high_score = int(file.read())
        self.update_score()

    def reset_score(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open(HIGH_SCORE_FILE, 'w') as file:
                file.write(str(self.high_score))
        self.score = 0
        self.update_score()

    def update_score(self):
        self.clear()
        self.write(f"Score: {self.score} High Score: {self.high_score}", align=ALIGNMENT, font=FONT)

    def add_score(self):
        self.score += 1
        self.update_score()

    def game_over(self):
        self.goto(0, 0)
        self.write(f"GAME OVER", align=ALIGNMENT, font=FONT)
