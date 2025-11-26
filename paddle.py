from turtle import Turtle
class Paddle(Turtle):
    def __init__(self,x, shape = "square", undobuffersize = 1000, visible = True):
        super().__init__(shape, undobuffersize, visible)
        self.color("white")
        self.penup()
        self.shapesize(stretch_len=1,stretch_wid=5)
        self.x = x
        self.goto(self.x,0)

    def up(self):
        y_cor1 = self.ycor()+20
        self.goto(self.xcor(),y_cor1)
    def down(self):
        y_cor2 = self.ycor()-20
        self.goto(self.xcor(),y_cor2)
    
