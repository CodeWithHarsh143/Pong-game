from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Score
import time

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.listen()
screen.tracer(0)

# paddle one
paddle_l = Paddle(-350)
# Controlling with key of paddle 1 (register before the loop)
screen.onkey(key="w", fun=paddle_l.up)
screen.onkey(key="s", fun=paddle_l.down)

# paddle second
paddle_r = Paddle(350)

# controlling with key

screen.onkey(key="p", fun=paddle_r.up)
screen.onkey(key="l", fun=paddle_r.down)
# Ball
ball = Ball()
score = Score()
# Game loop
game_is_on = True
try:
    while game_is_on:
        screen.update()
        time.sleep(ball.move_speed)
        ball.toRight()

        if ball.ycor()>280 or ball.ycor()< -280:
            ball.bounce_y()
        if ball.distance(paddle_r) < 50 and ball.xcor()>310 or ball.distance(paddle_l)<50 and ball.xcor()<-310 :
            ball.bounce_x()
        if ball.xcor()>380 :
            ball.reset_position()
            score.IncreaseLeft()  

        if ball.xcor()<-380:
            ball.reset_position()
            score.IncreaseRight() 
        

except Exception:
    # allow graceful exit on window close
    pass

screen.exitonclick()