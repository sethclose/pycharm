from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time

game_on = True
def exit_game():
    global game_on
    game_on = False

if game_on:
    screen = Screen()
    width = 600
    height = 600
    screen.setup(width=width, height=height)
    screen.bgcolor("black")
    screen.title("   Snake")
    screen.tracer(0)

    snake = Snake()
    food = Food()
    score = Scoreboard()

    game_on = True
    def exit_game():
        global game_on
        game_on = False

    screen.listen()
    screen.onkey(snake.up, "Up")
    screen.onkey(snake.down, "Down")
    screen.onkey(snake.left, "Left")
    screen.onkey(snake.right, "Right")
    screen.onkey(lambda: exit_game(), "q")

    while game_on:
        screen.update()
        snake.move()

        if snake.head.distance(food) < 20:
            food.refresh()
            score.add_score()
            snake.extend()

        if snake.hit_wall(width, height) or snake.hit_snake():
            score.reset_score()
            snake.reset_snake()
            food.refresh()

        time.sleep(0.1)


    screen.bye()
    #screen.exitonclick()