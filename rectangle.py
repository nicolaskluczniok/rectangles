import pgzrun
import random

WIDTH = 600
HEIGHT = 600

class Rectangle():
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = "purple"
    def drawrectangle(self):
        screen.draw.filled_rect(Rect(self.x, self.y, self.width, self.height), self.color)
rectangle1 = Rectangle(50,50,100,150)

def draw():
    screen.fill("black")
    rectangle1.drawrectangle()
def update():
    pass
pgzrun.go()
        
            
    