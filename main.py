from turtle import Screen
from paddle import Paddle
from ball import Ball
from score import Score
import time

screen = Screen()
screen.title('Pong')
screen.bgcolor('black')
screen.setup(width=800,height=600)
screen.tracer(0)

screen.listen()
paddle_left = Paddle(0)
score_left = Score(0)
screen.onkey(paddle_left.up, 'w')
screen.onkey(paddle_left.down, 's')
paddle_right = Paddle(1)
score_right = Score(1)
screen.onkey(paddle_right.up, 'Up')
screen.onkey(paddle_right.down, 'Down')

ball = Ball()

game_on = True
while game_on:
    screen.update()
    #time.sleep(0.1)
    #COLLESION WALL
    if ball.ycor() > 290 or ball.ycor() < -280:
        ball.new_direction_y()
    #COLLESION PADDLE
    if ball.distance(paddle_left) < 50 and ball.xcor() < -330 or ball.distance(paddle_right) < 50 and ball.xcor() > 330:
        print('Choque')
        ball.new_direction_x()
    #PADDLE LEFT MISSES
    if ball.xcor() < -390:
        score_right.increase_score()
        ball.reset_position()
    #PADDLE RIGHT MISSES
    if ball.xcor() > 390:
        score_left.increase_score()
        ball.reset_position()
        
    ball.move()

screen.exitonclick()