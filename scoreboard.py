from turtle import Turtle
class Score(Turtle):
    def __init__(self, shape = "classic", undobuffersize = 1000, visible = False):
        super().__init__(shape, undobuffersize, visible)
        self.penup()
        self.color("white")
        self.r_score = 0
        self.l_score = 0  
        self.updateScore()
    def updateScore(self):
        self.clear()
        self.goto(-100,200)
        self.write(self.l_score,align="center",font=("Courier",80,"normal"))
        self.goto(100,200)
        self.write(self.r_score,align="center",font=("Courier",80,"normal"))
    def IncreaseRight(self):
            self.r_score+=1
            self.updateScore()
    def IncreaseLeft(self):
         self.l_score+=1
         self.updateScore()

        
