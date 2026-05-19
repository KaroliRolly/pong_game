from turtle import Turtle

SCORE_POSITIONS = [(-100,270),(100,270)]
ALIGMENT = 'center'
FONT = ('Arial',15,'normal')

class Score(Turtle):
    def __init__(self, position):
        super().__init__()
        self.score = 0
        self.penup()
        self.hideturtle()
        self.goto(SCORE_POSITIONS[position])
        self.color('white')
        self.update_score()
        
    def update_score(self):
        self.write(f'Score: {self.score}', align=ALIGMENT, font=FONT)
    
    def increase_score(self):
        self.score += 1
        self.clear()
        self.update_score()
        
    def game_over(self):
        self.update_score()
        self.goto(0,0)
        self.color('white')
        self.write(f'GAME OVER', align=ALIGMENT, font=('Arial',20,'normal'))