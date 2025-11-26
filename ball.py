from turtle import Turtle

class Ball(Turtle):
    def __init__(self, shape = "circle", undobuffersize = 1000, visible = True):
        super().__init__(shape, undobuffersize, visible)
        self.color("white")
        self.penup()
        self.xmoves = 10
        self.ymoves  = 10
        self.move_speed  = 0.1
    def toRight(self):
        x_cor = self.xcor()+self.xmoves
        y_cor = self.ycor()+self.ymoves
        self.goto(x_cor,y_cor)
    
    def bounce_y(self):
        self.ymoves*=-1
    def bounce_x(self):
        self.xmoves*=-1
        self.move_speed*=0.1
    def reset_position(self):
        self.goto(0,0)
        self.move_speed = 0.9
        self.bounce_x()
    
        

