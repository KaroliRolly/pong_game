from turtle import Turtle
import random

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape('circle')
        self.color('white')
        self.penup()
        self.speed(0)
        self.starting_direction()
        
    def starting_direction(self):
        angle = random.randint(0, 360)
        while angle in [90, 270]:
            angle = random.randint(0, 360)
        self.setheading(angle)
    
    def new_direction_y(self):
        new_angle = 360 - self.heading()
        self.setheading(new_angle)
    
    def new_direction_x(self):
        new_angle = (180 - self.heading()) % 360
        self.setheading(new_angle)
        
    def move(self):
        self.forward(0.2)
    
    def reset_position(self):
        self.goto(0,0)
        self.starting_direction()