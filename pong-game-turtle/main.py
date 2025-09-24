from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
from score import Scoreboard
from time import sleep

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong")
screen.tracer(0)

left_paddle = Paddle(-350)
right_paddle = Paddle(+350)
ball = Ball()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(right_paddle.up, "Up")
screen.onkey(right_paddle.down, "Down")
screen.onkey(left_paddle.up, "g")
screen.onkey(left_paddle.down, "b")

game_on = True
sleep_time = 0.1
while game_on:
    screen.update()
    ball.move()

    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    if ((ball.distance(right_paddle) < 40 and ball.xcor() > 320) or
        (ball.distance(left_paddle) < 40 and ball.xcor() < -320)):
        ball.bounce_x()
        sleep_time *= 0.9

    if ball.xcor() > 390:
        ball.restart()
        scoreboard.left_score += 1
        scoreboard.update_score()
        sleep_time = 0.1
    if ball.xcor() < -390:
        ball.restart()
        scoreboard.right_score += 1
        scoreboard.update_score()
        sleep_time = 0.1

    sleep(sleep_time)

screen.exitonclick()